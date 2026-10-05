import 'package:flutter/services.dart';

typedef SmsCallback = void Function(String sender, String body, bool wasAborted);

class TelephonyBridgeService {
  static final TelephonyBridgeService instance = TelephonyBridgeService._internal();
  TelephonyBridgeService._internal();

  static const MethodChannel _channel = MethodChannel('com.finshield.app/telephony');
  SmsCallback? _onSmsReceived;

  Future<void> initialize(SmsCallback onSmsReceived) async {
    _onSmsReceived = onSmsReceived;
    _channel.setMethodCallHandler(_handleNativeCall);

    // Drain any pending SMS received prior to Flutter engine setup
    await drainPendingSms();
  }

  Future<dynamic> _handleNativeCall(MethodCall call) async {
    if (call.method == 'onSmsReceived') {
      final Map<dynamic, dynamic> args = call.arguments;
      final sender = args['sender'] as String? ?? 'Unknown';
      final body = args['body'] as String? ?? '';
      final wasAborted = args['wasAborted'] as bool? ?? false;

      _onSmsReceived?.call(sender, body, wasAborted);
    }
  }

  Future<bool> checkPermissions() async {
    try {
      final bool? result = await _channel.invokeMethod<bool>('checkPermissions');
      return result ?? false;
    } on MissingPluginException {
      return true;
    } catch (_) {
      return false;
    }
  }

  Future<bool> requestPermissions() async {
    try {
      final bool? result = await _channel.invokeMethod<bool>('requestPermissions');
      await drainPendingSms();
      return result ?? false;
    } on MissingPluginException {
      return true;
    } catch (_) {
      return false;
    }
  }

  Future<List<Map<String, dynamic>>> fetchInboxSms({int limit = 300}) async {
    try {
      final List<dynamic>? result = await _channel.invokeListMethod('fetchInboxSms', {'limit': limit});
      if (result == null) return [];
      return result.map((item) => Map<String, dynamic>.from(item as Map)).toList();
    } on MissingPluginException {
      return [];
    } catch (e) {
      return [];
    }
  }

  Future<void> drainPendingSms() async {
    try {
      final List<dynamic>? list = await _channel.invokeListMethod('getPendingSmsList');
      if (list != null && list.isNotEmpty) {
        for (final item in list) {
          final map = Map<String, dynamic>.from(item as Map);
          final sender = map['sender'] as String? ?? 'Unknown';
          final body = map['body'] as String? ?? '';
          final wasAborted = map['wasAborted'] as bool? ?? false;
          _onSmsReceived?.call(sender, body, wasAborted);
        }
      }
    } catch (_) {
      // In web/desktop development environments or error, ignore
    }
  }

  Future<void> simulateIncomingSms(String sender, String body) async {
    try {
      await _channel.invokeMethod('simulateSms', {
        'sender': sender,
        'body': body,
      });
    } on MissingPluginException {
      _onSmsReceived?.call(sender, body, false);
    }
  }
}
