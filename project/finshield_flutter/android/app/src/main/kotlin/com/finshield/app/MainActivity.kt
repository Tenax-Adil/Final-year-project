package com.finshield.app

import android.Manifest
import android.content.Context
import android.content.pm.PackageManager
import android.os.Build
import io.flutter.embedding.android.FlutterActivity
import io.flutter.embedding.engine.FlutterEngine
import io.flutter.plugin.common.MethodChannel

class MainActivity: FlutterActivity() {

    private val CHANNEL = "com.finshield.app/telephony"
    private var methodChannel: MethodChannel? = null
    private var permissionResultCallback: MethodChannel.Result? = null
    private val PERMISSION_REQUEST_CODE = 4401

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
                        result.success(true)
                    } else {
                        permissionResultCallback = result
                        requestPermissions(missing.toTypedArray(), PERMISSION_REQUEST_CODE)
                    }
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

        // Proactively ask for SMS permission if not yet granted
        if (checkSelfPermission(Manifest.permission.RECEIVE_SMS) != PackageManager.PERMISSION_GRANTED) {
            val perms = mutableListOf(Manifest.permission.RECEIVE_SMS, Manifest.permission.READ_SMS)
            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.TIRAMISU) {
                perms.add(Manifest.permission.POST_NOTIFICATIONS)
            }
            requestPermissions(perms.toTypedArray(), PERMISSION_REQUEST_CODE)
        }
    }

    override fun onRequestPermissionsResult(requestCode: Int, permissions: Array<out String>, grantResults: IntArray) {
        super.onRequestPermissionsResult(requestCode, permissions, grantResults)
        if (requestCode == PERMISSION_REQUEST_CODE) {
            val allGranted = grantResults.isNotEmpty() && grantResults.all { it == PackageManager.PERMISSION_GRANTED }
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
        super.onDestroy()
    }
}
