import os,plistlib,subprocess,shutil
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude'); A='out2/Payload/Sashileo.app'; shutil.rmtree('out2',True); os.makedirs(A)
ic=Image.new('RGB',(180,180),(255,148,51)); ImageDraw.Draw(ic).text((90,90),'S',font=ImageFont.truetype('/usr/share/fonts/truetype/quicksand/Quicksand-Bold.ttf',120),fill='white',anchor='mm'); ic.save(A+'/Icon@3x.png')
p=plistlib.load(open('out/Payload/Sashamine.app/Info.plist','rb'))
for k in ('UIApplicationSceneManifest','NSPhotoLibraryUsageDescription'): p.pop(k,None)
p.update(CFBundleExecutable='Sashileo',CFBundleIdentifier='com.sashamine.sashileo',CFBundleName='Sashileo',CFBundleDisplayName='Sashileo',UIUserInterfaceStyle='Dark')
plistlib.dump(p,open(A+'/Info.plist','wb'))
subprocess.run(f'clang -target arm64-apple-ios15.0 -isysroot sdks/iPhoneOS16.5.sdk -Istub -fobjc-arc -w -fuse-ld=lld sl/main.m -framework Foundation -framework UIKit -o {A}/Sashileo && cd out2 && zip -qr /mnt/user-data/outputs/Sashileo.ipa Payload',shell=True,check=True)
