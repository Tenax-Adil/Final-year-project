#!/bin/bash
export ANDROID_HOME=/home/adil/development/android-sdk
export ANDROID_SDK_ROOT=/home/adil/development/android-sdk
export JAVA_HOME=/home/adil/development/jdk-17
export PATH=$JAVA_HOME/bin:$ANDROID_HOME/cmdline-tools/latest/bin:$ANDROID_HOME/platform-tools:$ANDROID_HOME/emulator:/home/adil/development/flutter/bin:$PATH

if [ -z "$DISPLAY" ] && [ -S "/tmp/.X11-unix/X0" ]; then
    export DISPLAY=:0
fi

echo "📱 Launching FinShield Android Emulator with 4GB RAM & KVM Acceleration..."
exec /home/adil/development/android-sdk/emulator/emulator -avd FinShield_Pixel -memory 4096 "$@"
