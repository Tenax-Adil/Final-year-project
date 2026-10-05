package com.finshield.app

import android.app.Notification
import android.app.NotificationChannel
import android.app.NotificationManager
import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.os.Build
import android.provider.Telephony
import android.util.Log

/**
 * FinShield Real-Time Telephony BroadcastReceiver (Priority 999)
 * Intercepts incoming SMS at the OS root level for on-device threat analysis.
 */
class SmsReceiver : BroadcastReceiver() {

    companion object {
        private const val TAG = "FinShield_SmsReceiver"
        private const val CHANNEL_ID = "finshield_threat_alerts"
        var smsListener: ((sender: String, body: String, shouldAbort: Boolean) -> Unit)? = null
    }

    override fun onReceive(context: Context, intent: Intent) {
        if (intent.action == Telephony.Sms.Intents.SMS_RECEIVED_ACTION) {
            val messages = Telephony.Sms.Intents.getMessagesFromIntent(intent)
            if (messages.isNullOrEmpty()) return

            val sender = messages[0].displayOriginatingAddress ?: "Unknown"
            val bodyBuilder = StringBuilder()
            for (msg in messages) {
                bodyBuilder.append(msg.displayMessageBody)
            }
            val body = bodyBuilder.toString()

            Log.d(TAG, "SMS Intercepted from: $sender, length: ${body.length}")

            val isUrgentThreat = isHighConfidenceThreat(sender, body)

            if (isUrgentThreat) {
                try {
                    abortBroadcast()
                    Log.w(TAG, "THREAT ABORTED: Notification suppressed for sender: $sender")
                } catch (e: Exception) {
                    Log.e(TAG, "abortBroadcast skipped: ${e.message}")
                }
                showThreatNotification(context, sender, body)
            }

            // If app is currently running in foreground
            if (smsListener != null) {
                smsListener?.invoke(sender, body, isUrgentThreat)
            } else {
                // Save to SharedPreferences so Flutter picks it up upon launch
                savePendingSms(context, sender, body, isUrgentThreat)
            }
        }
    }

    private fun savePendingSms(context: Context, sender: String, body: String, wasAborted: Boolean) {
        val prefs = context.getSharedPreferences("finshield_sms", Context.MODE_PRIVATE)
        val currentSet = prefs.getStringSet("pending_sms_set", null)?.toMutableSet() ?: mutableSetOf()
        currentSet.add("$sender|||$body|||$wasAborted")
        prefs.edit().putStringSet("pending_sms_set", currentSet).apply()
    }

    private fun isHighConfidenceThreat(sender: String, body: String): Boolean {
        val lowerBody = body.lowercase()

        // 1. Phishing & urgent scam keywords
        val threatKeywords = listOf(
            "electricity", "power cut", "disconnected", "unpaid", "bill unpaid",
            "yono", "sbi", "hdfc", "icici", "pan card", "kyc", "blocked",
            "suspended", "urgent", "update immediately", "apk download", "cashback",
            "lottery", "winner", "reward", "failed delivery", "reschedule",
            "bijli", "light cut", "challan", "traffic fine", "penalty", "account will be",
            "verify now", "click here", "dear customer"
        )
        val hasKeyword = threatKeywords.any { lowerBody.contains(it) }

        // 2. Abusive or shortened URLs
        val hasSuspiciousUrl = lowerBody.contains("bit.ly/") ||
                lowerBody.contains("tinyurl.com/") ||
                lowerBody.contains("is.gd/") ||
                lowerBody.contains("rb.gy/") ||
                lowerBody.contains(".top") ||
                lowerBody.contains(".xyz") ||
                lowerBody.contains(".cc") ||
                lowerBody.contains(".club") ||
                lowerBody.contains(".link") ||
                lowerBody.contains(".live") ||
                lowerBody.contains("http://") ||
                lowerBody.contains("https://")

        // 3. Sender is a personal 10-digit mobile claiming institutional identity
        val cleanSender = sender.replace("+91", "").replace(" ", "").replace("-", "")
        val isPersonalNumber = cleanSender.length == 10 && cleanSender.all { it.isDigit() }

        return (hasKeyword && hasSuspiciousUrl) || 
               (hasKeyword && isPersonalNumber) || 
               (hasSuspiciousUrl && isPersonalNumber) ||
               (hasKeyword && lowerBody.contains("pay"))
    }

    private fun showThreatNotification(context: Context, sender: String, body: String) {
        try {
            val notificationManager = context.getSystemService(Context.NOTIFICATION_SERVICE) as NotificationManager

            if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                val channel = NotificationChannel(
                    CHANNEL_ID,
                    "FinShield Security Alerts",
                    NotificationManager.IMPORTANCE_HIGH
                ).apply {
                    description = "Quarantined smishing alerts"
                    enableVibration(true)
                }
                notificationManager.createNotificationChannel(channel)
            }

            val launchIntent = context.packageManager.getLaunchIntentForPackage(context.packageName)?.apply {
                flags = Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP
            }
            val pendingIntent = PendingIntent.getActivity(
                context, 0, launchIntent,
                if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.M) PendingIntent.FLAG_IMMUTABLE else 0
            )

            val builder = if (Build.VERSION.SDK_INT >= Build.VERSION_CODES.O) {
                Notification.Builder(context, CHANNEL_ID)
            } else {
                Notification.Builder(context)
            }

            val notification = builder
                .setSmallIcon(android.R.drawable.ic_dialog_alert)
                .setContentTitle("🛡️ FinShield Scam Blocked!")
                .setContentText("Suspicious SMS from $sender was quarantined.")
                .setStyle(Notification.BigTextStyle().bigText("Scam text intercepted from $sender: \"$body\""))
                .setAutoCancel(true)
                .setContentIntent(pendingIntent)
                .build()

            notificationManager.notify((System.currentTimeMillis() % 100000).toInt(), notification)
        } catch (e: Exception) {
            Log.e(TAG, "Notification error: ${e.message}")
        }
    }
}
