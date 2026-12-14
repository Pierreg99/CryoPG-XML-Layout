namespace CryoXml;
public partial class MainWindow : System.Windows.Window {
    public MainWindow() => InitializeComponent();
    private void Launch(object sender, System.Windows.RoutedEventArgs e) => Status.Text = "Ready";
}
