import re,glob,os,plistlib
os.chdir('/home/claude/sm')
def sub(f,a,b):
    s=open(f).read(); s,n=re.subn(a,lambda m:b,s,count=1,flags=re.S); assert n,(f,a); open(f,'w').write(s)
T={'Kernel':0,'PAC':1,'PPL':2}; ex=[('Terminus',0,2000)]
for f in glob.glob('Exploits/*/Info.plist'):
    d=plistlib.load(open(f,'rb')); n=f.split('/')[1]
    for k,v in d['DPExploitFlavors'].items():
        ex.append((n if k=='default' else f'{n} ({k})',T[d['DPExploitType']],v.get('DPFlavorPriority',0)))
ex.sort(key=lambda e:(-e[2],e[0]))
# momentarius is the SPTM default
rows=','.join(f'@[@"{n}",@{t},@{5000 if n=="momentarius" else p}]' for n,t,p in ex)
sub('Jailbreak/DOExploit.m',r'\+ \(instancetype\)fake:.*?\n@end',f'''+ (NSArray *)fakesOfType:(int)t {{
    static NSArray *all; if (!all) {{ NSMutableArray *m=[NSMutableArray new]; for (NSArray *r in @[{rows}]) {{ DOExploit *x=[self new]; x.name=r[0]; x.identifier=r[0]; x.type=(ExploitType)[r[1] intValue]; x.priority=[r[2] intValue]; [m addObject:x]; }} all=m; }}
    NSMutableArray *o=[NSMutableArray new]; for (DOExploit *x in all) if ((int)x.type==t) [o addObject:x];
    [o sortUsingDescriptors:@[[NSSortDescriptor sortDescriptorWithKey:@"priority" ascending:NO]]]; return o;
}}
@end''')
sub('Jailbreak/DOExploit.h',r'\+ \(instancetype\)fake:\(int\)t;','+ (NSArray *)fakesOfType:(int)t;')
f='Jailbreak/DOExploitManager.m'; s=open(f).read()
s=s.replace('return [NSSet setWithObject:[DOExploit fake:a1]];','return [NSSet setWithArray:[DOExploit fakesOfType:a1]];')
s=re.sub(r'\[DOExploit fake:(\d)\]',r'[DOExploit fakesOfType:\1].firstObject',s); open(f,'w').write(s)
f='Jailbreak/DOEnvironmentManager.m'
def body(name,code):
    sub(f,r'(?<=\n)- \([^)]*\)'+name+r' \{[^\n]*\}(?=\n)',code)
body('isJailbroken','- (BOOL)isJailbroken { return [NSUserDefaults.standardUserDefaults integerForKey:@"jb"] == bootTime(); }')
body('isBootstrapped','- (BOOL)isBootstrapped { return [self isJailbroken]; }')
body('jailbrokenVersion','- (NSString *)jailbrokenVersion { return [self isJailbroken] ? @"1.0" : nil; }')
for n,sig in (('respring','void'),('rebootUserspace','void'),('reboot','void')): body(n,f'- ({sig}){n} {{ exit(0); }}')
sub(f,r'@implementation','#import <sys/sysctl.h>\nstatic long bootTime(void){ struct timeval t={0}; size_t n=sizeof(t); sysctlbyname("kern.boottime",&t,&n,NULL,0); return t.tv_sec; }\n@implementation')
keys=["Patchfinding","Building Phys R/W Primitive","Elevating Privileges","Cleaning Up Exploits","Loading BaseBin TrustCache","Initializing Environment","Initializing Protection","Applying Bind Mount","Rebooting Userspace"]
arr=','.join(f'@"{k}"' for k in keys)
sub('UI/DOMainViewController.m',r'- \(void\)startJailbreak\n\{.*?\n\}\n',f'''- (void)startJailbreak
{{
    NSArray *keys = @[{arr}];
    [[DOUIManager sharedInstance] startLogCapture];
    for (int i = 0; i <= keys.count; i++) {{
        dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)((i + 1) * 0.9 * NSEC_PER_SEC)), dispatch_get_main_queue(), ^{{
            if (i < keys.count) {{ [[DOUIManager sharedInstance] sendLog:DOLocalizedString(keys[i]) debug:NO]; return; }}
            struct timeval t = {{0}}; size_t n = sizeof(t); sysctlbyname("kern.boottime", &t, &n, NULL, 0);
            [NSUserDefaults.standardUserDefaults setInteger:t.tv_sec forKey:@"jb"];
            [[DOUIManager sharedInstance] completeJailbreak];
            [self fadeToBlack:^{{ exit(0); }}];
        }});
    }}
}}
''')
for f in glob.glob('*.lproj/Localizable.strings'):
    s=open(f).read().replace('parody of Dopamine by opa334','based on Dopamine by opa334'); open(f,'w').write(s)
