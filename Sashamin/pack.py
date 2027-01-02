import os,glob,shutil,plistlib,subprocess
from PIL import Image,ImageDraw,ImageFont
os.chdir('/home/claude/sm'); A='/home/claude/out/Payload/Sashamine.app'
shutil.rmtree('/home/claude/out',True); os.makedirs(A)
for f in glob.glob('UI/**/*.plist',recursive=True)+glob.glob('Resources/LICENSE*'): shutil.copy(f,A)
for d in glob.glob('*.lproj'):
    if d!='Base.lproj': shutil.copytree(d,f'{A}/{d}')
for d in glob.glob('Assets.xcassets/**/*.imageset',recursive=True):
    n=os.path.basename(d)[:-9]
    for f in os.listdir(d):
        stem,ext=os.path.splitext(f)
        if ext.lower() in('.png','.jpg','.jpeg'):
            suf=stem[stem.index('@'):] if '@' in stem else ''
            shutil.copy(f'{d}/{f}',f'{A}/{n}{suf}{ext.lower()}')
font=lambda s:ImageFont.truetype('/usr/share/fonts/truetype/quicksand/Quicksand-Bold.ttf',s)
for k,s in ((1,''),(2,'@2x'),(3,'@3x')):
    im=Image.new('RGBA',(200*k,40*k)); ImageDraw.Draw(im).text((0,20*k),'Sashamine',font=font(32*k),fill='white',anchor='lm'); im.save(f'{A}/Dopamine{s}.png')
ic=Image.new('RGB',(180,180),(30,150,100)); ImageDraw.Draw(ic).text((90,90),'S',font=font(120),fill='white',anchor='mm'); ic.save(f'{A}/Icon@3x.png')
p=plistlib.load(open('Info.plist','rb'))
p={k:v for k,v in p.items() if not(isinstance(v,str) and '$(' in v) and k not in('UILaunchStoryboardName','CFBundleIcons','CFBundleURLTypes')}
p.update(CFBundleExecutable='Sashamine',CFBundleIdentifier='com.sashamine.app',CFBundleName='Sashamine',CFBundleDisplayName='Sashamine',CFBundlePackageType='APPL',CFBundleShortVersionString='1.0',CFBundleVersion='1',MinimumOSVersion='15.0',CFBundleSupportedPlatforms=['iPhoneOS'],UIDeviceFamily=[1,2],UILaunchScreen={},CFBundleDevelopmentRegion='en',CFBundleIcons={'CFBundlePrimaryIcon':{'CFBundleIconFiles':['Icon']}},NSPhotoLibraryUsageDescription='Pick a boot logo image.')
plistlib.dump(p,open(f'{A}/Info.plist','wb'))
shutil.copy('Sashamine',A)
subprocess.run('cd /home/claude/out && zip -qr /mnt/user-data/outputs/Sashamine.ipa Payload',shell=True,check=True)
