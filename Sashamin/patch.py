import re,glob,os
os.chdir('/home/claude/sm')
body={'sharedManager':'static id s; if(!s) s=[self new]; return s;','versionSupportString':'return @"iOS 27.0 - 27.2.1 (SPTM)";',
'appVersion':'return @"1.0";','appVersionDisplayString':'return @"1.0";','systemVersion':'return UIDevice.currentDevice.systemVersion;',
'isSupported':'return YES;','isArm64e':'return YES;','isSPTM':'return YES;','isPACBypassRequired':'return YES;','isPPLBypassRequired':'return YES;',
'isTweakInjectionEnabled':'return YES;','runUnsandboxed':'a1();','runAsRoot':'a1();',
'availableExploitsForType':'return [NSSet setWithObject:[DOExploit fake:a1]];'}
for t,n in (('Kernel',0),('PAC',1),('PPL',2)):
    for p in ('preferred','selected'):
        k=p+t+('Exploit' if t=='Kernel' else 'Bypass'); body[k]=f'return [DOExploit fake:{n}];'
for c in ['DOEnvironmentManager','DOExploitManager','DOExploit','DOJailbreaker']:
    h=open(f'Jailbreak/{c}.h').read(); h=h[h.index('@interface'):]
    out=f'#import <UIKit/UIKit.h>\n#import "DOExploit.h"\n#import "{c}.h"\n@implementation {c}\n'
    for m in re.findall(r'^([-+] *\([^;{]*);',h,re.M):
        name=re.match(r'[-+] *\((?:[^()]|\([^()]*\)|\((?:[^()]|\([^()]*\))*\))*\) *(\w+)',m); name=name.group(1) if name else ''
        sig=m
        if name in ('runUnsandboxed','runAsRoot'): sig=m.split(':')[0]+':(void (^)(void))a1'
        if name=='availableExploitsForType': sig=m.split(':')[0]+':(ExploitType)a1'
        ret='' if re.match(r'[-+] *\(void\)',m) else 'return 0;'
        out+=f'{sig} {{ {body.get(name,ret)} }}\n'
    for t,name in re.findall(r'@property *\([^)]*readonly[^)]*\) *([\w<> ]+\*) *(\w+);',h):
        if name in body: out+=f'- ({t}){name} {{ {body[name]} }}\n'
    if c=='DOExploit':
        out+='- (NSString *)displayName { return self.name; }\n+ (instancetype)fake:(int)t { static DOExploit *e[8]; if(!e[t&7]){ DOExploit *x=[self new]; x.name=@[@"sashafd",@"sashaBypass",@"sashaSPTM"][t%3]; x.identifier=x.name; x.type=(ExploitType)t; e[t&7]=x;} return e[t&7]; }\n'
        open(f'Jailbreak/{c}.h','a').write('\n@interface DOExploit (Fake)\n+ (instancetype)fake:(int)t;\n@end\n')
    open(f'Jailbreak/{c}.m','w').write(out+'@end\n')
def sub(f,a,b,flags=re.S):
    s=open(f).read(); s,n=re.subn(a,lambda m:b,s,count=1,flags=flags); assert n,(f,a); open(f,'w').write(s)
sub('UI/DOMainViewController.m',r'- \(void\)startJailbreak\n\{.*?\n\}\n','''- (void)startJailbreak
{
    NSArray *lines = @[@"Gathering nothing", @"Exploiting kernel (not really)", @"Bypassing SPTM (in your dreams)", @"Installing zero files"];
    for (int i = 0; i <= lines.count; i++) {
        dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)((i + 1) * 1.2 * NSEC_PER_SEC)), dispatch_get_main_queue(), ^{
            if (i < lines.count) { [[DOUIManager sharedInstance] sendLog:lines[i] debug:NO]; return; }
            [[DOUIManager sharedInstance] completeJailbreak];
            UIAlertController *a = [UIAlertController alertControllerWithTitle:@"jailbreak successful ?" message:nil preferredStyle:UIAlertControllerStyleAlert];
            [a addAction:[UIAlertAction actionWithTitle:@"OK" style:UIAlertActionStyleDefault handler:nil]];
            [self presentViewController:a animated:YES completion:nil];
        });
    }
}
''')
sub('UI/DOUIManager.m',r'- \(NSArray \*\)getLatestReleases\n\{','- (NSArray *)getLatestReleases\n{\n    return @[];')
sub('UI/Settings/DOCreditsViewController.m',r'@"Dopamine %@ - %@"','@"Sashamine %@ - %@"')
sub('UI/Settings/Credits.plist','Dopamine Settings','Sashamine is a parody of Dopamine by opa334. It does nothing.',0) if 'Dopamine Settings' in open('UI/Settings/Credits.plist').read() else None
for f in glob.glob('*.lproj/Localizable.strings'):
    s=open(f).read(); s=re.sub(r'("Credits_Made_By" *= *)"[^"]*"',r'\1"parody of Dopamine by opa334"',s); open(f,'w').write(s)
open('main.m','w').write('#import <UIKit/UIKit.h>\n#import "DOAppDelegate.h"\nint main(int c,char *v[]){@autoreleasepool{return UIApplicationMain(c,v,nil,NSStringFromClass([DOAppDelegate class]));}}\n')
