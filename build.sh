#!/bin/bash
set -eu
export PATH="$JAVA_HOME/bin:${BUILD_TOOLS:-$ANDROID_HOME/build-tools/35.0.0}:$PATH"
jar=${ANDROID_JAR:-$ANDROID_HOME/platforms/android-35/android.jar}
mkdir -p build
javac --release 8 -cp "$jar" -d build Main.java
d8 --lib "$jar" --min-api 26 --output build build/jp/ocero/shiome/Main.class
aapt2 link -I "$jar" --manifest AndroidManifest.xml -A assets -o build/raw.apk
(cd build && zip -q raw.apk classes.dex)
zipalign -f 4 build/raw.apk build/aligned.apk
if [ ! -f build/test.jks ]; then
 keytool -genkeypair -alias debug -keystore build/test.jks -storepass android -keypass android -dname CN=Debug -keyalg RSA -validity 10000
fi
apksigner sign --ks build/test.jks --ks-pass pass:android --out Shiome.apk build/aligned.apk
apksigner verify --verbose Shiome.apk
