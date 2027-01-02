#import <UIKit/UIKit.h>
#define TINT [UIColor colorWithRed:1 green:0.58 blue:0.2 alpha:1]
static NSArray *Pkgs(void){ return @[@[@"SnowBoard Lite",@"Themes for your icons",@"paintbrush.fill"],@[@"BarTint",@"Colour your status bar",@"paintpalette.fill"],@[@"DockDash",@"A bigger, cleaner dock",@"dock.rectangle"],@[@"LockClock+",@"Custom Lock Screen clock",@"clock.fill"],@[@"QuietBanners",@"Smaller notifications",@"bell.slash.fill"],@[@"FolderFlex",@"Folders in any grid",@"folder.fill"],@[@"PreferenceLoader",@"Settings for tweaks",@"gearshape.fill"],@[@"ElleKit",@"Tweak injection library",@"syringe.fill"]]; }
static BOOL Has(NSString *n){ return [[NSUserDefaults.standardUserDefaults arrayForKey:@"got"] containsObject:n]; }

@interface Detail : UIViewController @property NSArray *p; @property UIButton *b; @property UITextView *log; @end
@implementation Detail
- (void)viewDidLoad {
    [super viewDidLoad]; self.view.backgroundColor = UIColor.systemBackgroundColor; self.title = self.p[0];
    UILabel *d = [UILabel new]; d.text = self.p[1]; d.textColor = UIColor.secondaryLabelColor;
    UIButtonConfiguration *c = UIButtonConfiguration.filledButtonConfiguration; c.title = Has(self.p[0]) ? @"Installed" : @"Get";
    self.b = [UIButton buttonWithConfiguration:c primaryAction:nil]; self.b.enabled = !Has(self.p[0]);
    [self.b addTarget:self action:@selector(get) forControlEvents:UIControlEventTouchUpInside];
    self.log = [UITextView new]; self.log.editable = NO; self.log.font = [UIFont monospacedSystemFontOfSize:13 weight:UIFontWeightRegular];
    UIStackView *s = [[UIStackView alloc] initWithArrangedSubviews:@[d, self.b, self.log]]; s.axis = UILayoutConstraintAxisVertical; s.spacing = 20; s.translatesAutoresizingMaskIntoConstraints = NO;
    [self.view addSubview:s]; UILayoutGuide *g = self.view.safeAreaLayoutGuide;
    [NSLayoutConstraint activateConstraints:@[[s.topAnchor constraintEqualToAnchor:g.topAnchor constant:20],[s.leadingAnchor constraintEqualToAnchor:g.leadingAnchor constant:20],[s.trailingAnchor constraintEqualToAnchor:g.trailingAnchor constant:-20],[s.bottomAnchor constraintEqualToAnchor:g.bottomAnchor]]];
}
- (void)get {
    self.b.enabled = NO;
    NSArray *l = @[@"Downloading package…",@"Verifying…",@"Unpacking…",@"Configuring…",@"Done."];
    for (int i = 0; i < l.count; i++) dispatch_after(dispatch_time(DISPATCH_TIME_NOW, (int64_t)((i+1)*0.7*NSEC_PER_SEC)), dispatch_get_main_queue(), ^{
        self.log.text = [self.log.text stringByAppendingFormat:@"%@\n", l[i]];
        if (i != l.count - 1) return;
        NSArray *got = [NSUserDefaults.standardUserDefaults arrayForKey:@"got"] ?: @[];
        [NSUserDefaults.standardUserDefaults setObject:[got arrayByAddingObject:self.p[0]] forKey:@"got"];
        UIAlertController *a = [UIAlertController alertControllerWithTitle:@"Restart SpringBoard" message:@"Restart to finish installing." preferredStyle:UIAlertControllerStyleAlert];
        [a addAction:[UIAlertAction actionWithTitle:@"Later" style:UIAlertActionStyleCancel handler:nil]];
        [a addAction:[UIAlertAction actionWithTitle:@"Restart" style:UIAlertActionStyleDefault handler:^(UIAlertAction *x){ exit(0); }]];
        [self presentViewController:a animated:YES completion:nil];
    });
}
@end

@interface List : UITableViewController <UISearchResultsUpdating> @property int kind; @property NSString *q; @end
@implementation List
- (void)viewDidLoad {
    [super viewDidLoad]; self.navigationController.navigationBar.prefersLargeTitles = YES;
    if (self.kind == 3) { UISearchController *s = [[UISearchController alloc] initWithSearchResultsController:nil]; s.searchResultsUpdater = self; s.obscuresBackgroundDuringPresentation = NO; self.navigationItem.searchController = s; }
}
- (void)viewWillAppear:(BOOL)a { [super viewWillAppear:a]; [self.tableView reloadData]; }
- (void)updateSearchResultsForSearchController:(UISearchController *)s { self.q = s.searchBar.text; [self.tableView reloadData]; }
- (NSArray *)rows {
    if (self.kind == 1) return @[@[@"Chariz",@"repo.chariz.com",@"shippingbox.fill"],@[@"Havoc",@"havoc.app",@"shippingbox.fill"],@[@"BigBoss",@"apt.thebigboss.org",@"shippingbox.fill"],@[@"Procursus",@"apt.procurs.us",@"shippingbox.fill"],@[@"ElleKit",@"ellekit.space",@"shippingbox.fill"]];
    return [Pkgs() filteredArrayUsingPredicate:[NSPredicate predicateWithBlock:^BOOL(NSArray *p, id b){
        if (self.kind == 2) return Has(p[0]);
        return !self.q.length || [p[0] localizedCaseInsensitiveContainsString:self.q]; }]];
}
- (NSInteger)tableView:(UITableView *)t numberOfRowsInSection:(NSInteger)s { return self.rows.count; }
- (NSString *)tableView:(UITableView *)t titleForFooterInSection:(NSInteger)s { return self.kind == 1 ? @"Sashileo is a parody. Nothing gets downloaded or installed." : nil; }
- (UITableViewCell *)tableView:(UITableView *)t cellForRowAtIndexPath:(NSIndexPath *)i {
    UITableViewCell *c = [[UITableViewCell alloc] initWithStyle:UITableViewCellStyleSubtitle reuseIdentifier:nil]; NSArray *p = self.rows[i.row];
    c.textLabel.text = p[0]; c.detailTextLabel.text = p[1]; c.imageView.image = [UIImage systemImageNamed:p[2]] ?: [UIImage systemImageNamed:@"cube.fill"];
    if (self.kind != 1) c.accessoryType = UITableViewCellAccessoryDisclosureIndicator; return c;
}
- (void)tableView:(UITableView *)t didSelectRowAtIndexPath:(NSIndexPath *)i {
    [t deselectRowAtIndexPath:i animated:YES]; if (self.kind == 1) return;
    Detail *d = [Detail new]; d.p = self.rows[i.row]; [self.navigationController pushViewController:d animated:YES];
}
@end

@interface App : UIResponder <UIApplicationDelegate> @property (nonatomic) UIWindow *window; @end
@implementation App
- (BOOL)application:(UIApplication *)a didFinishLaunchingWithOptions:(NSDictionary *)o {
    NSArray *tabs = @[@[@"Featured",@"star.fill"],@[@"Sources",@"square.stack.fill"],@[@"Installed",@"checkmark.circle.fill"],@[@"Search",@"magnifyingglass"]];
    NSMutableArray *v = [NSMutableArray new];
    for (int i = 0; i < 4; i++) { List *l = [[List alloc] initWithStyle:UITableViewStyleInsetGrouped]; l.kind = i; l.title = tabs[i][0];
        UINavigationController *n = [[UINavigationController alloc] initWithRootViewController:l]; n.tabBarItem.image = [UIImage systemImageNamed:tabs[i][1]]; [v addObject:n]; }
    UITabBarController *t = [UITabBarController new]; t.viewControllers = v;
    self.window = [[UIWindow alloc] initWithFrame:UIScreen.mainScreen.bounds]; self.window.tintColor = TINT;
    self.window.rootViewController = t; [self.window makeKeyAndVisible]; return YES;
}
@end
int main(int c, char *v[]){ @autoreleasepool { return UIApplicationMain(c, v, nil, @"App"); } }
