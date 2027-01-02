cd /home/claude/sm; SDK=/home/claude/sdks/iPhoneOS16.5.sdk
INC="-I/home/claude/stub -I."; for d in $(find UI Jailbreak Extensions -type d); do INC="$INC -I$d"; done
rm -rf obj; mkdir obj; i=0
for f in UI/*.m UI/*/*.m UI/*/*/*.m Extensions/*.m "App Delegates"/*.m main.m Jailbreak/{DOEnvironmentManager,DOExploitManager,DOExploit,DOJailbreaker,DOPreferenceManager}.m; do i=$((i+1))
 clang -target arm64-apple-ios15.0 -isysroot $SDK -fobjc-arc -w -include UIKit/UIKit.h -include CoreServices/CoreServices.h $INC -I"App Delegates" -c "$f" -o obj/$i.o 2>&1 | grep error: | head -3; done 2>&1 | sort -u | head -12
clang -target arm64-apple-ios15.0 -isysroot $SDK -fuse-ld=lld -fobjc-arc obj/*.o -F$SDK/System/Library/PrivateFrameworks $(for f in Foundation UIKit CoreGraphics QuartzCore Photos PhotosUI LocalAuthentication CoreServices ImageIO CoreImage Preferences; do printf ' -framework %s' $f; done) -o Sashamine 2>&1 | head -20
