package com.finshield.app

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.database.ContentObserver
import android.net.Uri
import android.os.Build
import android.os.Handler
import android.os.Looper
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel

class MainActivity: FlutterActivity() {

    private val CHANNEL = "com.finshield.app/telephony"
    private var methodChannel: MethodChannel? = null
    private var permissionResultCallback: MethodChannel.Result? = null
    private val PERMISSION_REQUEST_CODE = 4401
    private var smsObserver: ContentObserver? = null
    private var lastObservedSmsId: String? = null

    override fun configureFlutterEngine(flutterEngine: FlutterEngine) {
        super.configureFlutterEngine(flutterEngine)

        methodChannel = MethodChannel(flutterEngine.dartExecutor.binaryMessenger, CHANNEL)

        methodChannel?.setMethodCallHandler { call, result ->
            when (call.method) {
                "checkPermissions" -> {
                    val hasReceive = checkSelfPermission(Manifest.permission.RECEIVE_SMS) == PackageManager.PERMISSION_GRANTED
                    val hasRead = checkSelfPermission(Manifest.permission.READ_SMS) == PackageManager.PERMISSION_GRANTED
                    result.success(hasReceive && hasRead)
                }
                "requestPermissions" -> {
                    val permsToRequest = mutableListOf(
                        Manifest.permission.RECEIVE_SMS,
                        Manifest.permission.READ_SMS
                    )
                    if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                        permsToRequest.add(Manifest.permission.POST_NOTIFICATIONS)
                    }

                    val missing = permsToRequest.filter {
                        checkSelfPermission(it) != PackageManager.PERMISSION_GRANTED
                    }

                    if (missing.isEmpty()) {
                        registerSmsObserver()
                        result.success(true)
                    } else {
                        permissionResultCallback = result
                        requestPermissions(missing.toTypedArray(), PERMISSION_REQUEST_CODE)
                    }
                }
                "fetchInboxSms" -> {
                    val limit = call.argument<Int>("limit") ?: 300
                    val smsList = fetchSmsFromInbox(limit)
                    result.success(smsList)
                }
                "getPendingSmsList" -> {
                    val prefs = getSharedPreferences("finshield_sms", Context.MODE_PRIVATE)
                    val rawSet = prefs.getStringSet("pending_sms_set", null)
                    val resultList = mutableListOf<Map<String, Any>>()
                    if (!rawSet.isNullOrEmpty()) {
                        for (item in rawSet) {
                            val parts = item.split("|||")
                            if (parts.size >= 3) {
                                resultList.add(mapOf(
                                    "sender" to parts[0],
                                    "body" to parts[1],
                                    "wasAborted" to parts[2].toBoolean(),
                                    "timestamp" to System.currentTimeMillis()
                                ))
                            }
                        }
                        prefs.edit().remove("pending_sms_set").apply()
                    }
                    result.success(resultList)
                }
                "simulateSms" -> {
                    val sender = call.argument<String>("sender") ?: "Unknown"
                    val body = call.argument<String>("body") ?: ""
                    forwardSmsToFlutter(sender, body, false)
                    result.success(true)
                }
                else -> {
                    result.notImplemented()
                }
            }
        }

        // Connect SmsReceiver to MethodChannel
        SmsReceiver.smsListener = { sender, body, wasAborted ->
            runOnUiThread {
                forwardSmsToFlutter(sender, body, wasAborted)
            }
        }

        // Register ContentObserver if READ_SMS is granted
        if (checkSelfPermission(Manifest.permission.READ_SMS) == PackageManager.PERMISSION_GRANTED) {
            registerSmsObserver()
        }

        // Proactively ask for SMS permission if not yet granted
        if (checkSelfPermission(Manifest.permission.RECEIVE_SMS) != PackageManager.PERMISSION_GRANTED ||
            checkSelfPermission(Manifest.permission.READ_SMS) != PackageManager.PERMISSION_GRANTED) {
            val perms = mutableListOf(Manifest.permission.RECEIVE_SMS, Manifest.permission.READ_SMS)
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                perms.add(Manifest.permission.POST_NOTIFICATIONS)
            }
            requestPermissions(perms.toTypedArray(), PERMISSION_REQUEST_CODE)
        }
    }

    private fun fetchSmsFromInbox(limit: Int): List<Map<String, Any>> {
        val list = mutableListOf<Map<String, Any>>()
        if (checkSelfPermission(Manifest.permission.READ_SMS) != PackageManager.PERMISSION_GRANTED) {
            return list
        }

        val uri = Uri.parse("content://sms/inbox")
        val projection = arrayOf("_id", "address", "body", "date")
        val sortOrder = "date DESC LIMIT $limit"

        try {
            contentResolver.query(uri, projection, null, null, sortOrder)?.use { cursor ->
                val idIdx = cursor.getColumnIndex("_id")
                val addressIdx = cursor.getColumnIndex("address")
                val bodyIdx = cursor.getColumnIndex("body")
                val dateIdx = cursor.getColumnIndex("date")

                while (cursor.moveToNext()) {
                    val id = if (idIdx != -1) cursor.getString(idIdx) else ""
                    val sender = if (addressIdx != -1) cursor.getString(addressIdx) ?: "Unknown" else "Unknown"
                    val body = if (bodyIdx != -1) cursor.getString(bodyIdx) ?: "" else ""
                    val date = if (dateIdx != -1) cursor.getLong(dateIdx) else System.currentTimeMillis()

                    list.add(mapOf(
                        "id" to id,
                        "sender" to sender,
                        "body" to body,
                        "timestamp" to date
                    ))
                }
            }
        } catch (e: Exception) {
            e.printStackTrace()
        }

        return list
    }

    private fun registerSmsObserver() {
        if (smsObserver != null) return
        val uri = Uri.parse("content://sms")
        smsObserver = object : ContentObserver(Handler(Looper.getMainLooper())) {
            override fun onChange(selfChange: Boolean, uri: Uri?) {
                super.onChange(selfChange, uri)
                fetchLatestSmsAndNotify()
            }
        }
        contentResolver.registerContentObserver(uri, true, smsObserver!!)
    }

    private fun fetchLatestSmsAndNotify() {
        if (checkSelfPermission(Manifest.permission.READ_SMS) != PackageManager.PERMISSION_GRANTED) return
        val inboxUri = Uri.parse("content://sms/inbox")
        try {
            contentResolver.query(inboxUri, arrayOf("_id", "address", "body", "date"), null, null, "date DESC LIMIT 1")?.use { cursor ->
                if (cursor.moveToFirst()) {
                    val id = cursor.getString(cursor.getColumnIndexOrThrow("_id"))
                    val sender = cursor.getString(cursor.getColumnIndexOrThrow("address")) ?: "Unknown"
                    val body = cursor.getString(cursor.getColumnIndexOrThrow("body")) ?: ""

                    if (id != lastObservedSmsId) {
                        lastObservedSmsId = id
                        forwardSmsToFlutter(sender, body, false)
                    }
                }
            }
        } catch (e: Exception) {
            e.printStackTrace()
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == PERMISSION_REQUEST_CODE) {
            val allGranted = grantResults.isNotEmpty() && grantResults.all { it == PackageManager.PERMISSION_GRANTED }
            if (allGranted) {
                registerSmsObserver()
            }
            permissionResultCallback?.success(allGranted)
            permissionResultCallback = null
        }
    }

    private fun forwardSmsToFlutter(sender: String, body: String, wasAborted: Boolean) {
        val payload = mapOf(
            "sender" to sender,
            "body" to body,
            "wasAborted" to wasAborted,
            "timestamp" to System.currentTimeMillis()
        )
        methodChannel?.invokeMethod("onSmsReceived", payload)
    }

    override fun onDestroy() {
        SmsReceiver.smsListener = null
        smsObserver?.let { contentResolver.unregisterContentObserver(it) }
        smsObserver = null
        super.onDestroy()
    }
}
