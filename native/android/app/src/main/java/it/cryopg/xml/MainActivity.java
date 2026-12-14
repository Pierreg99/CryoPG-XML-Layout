package it.cryopg.xml;
import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;
public final class MainActivity extends Activity {
    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        setContentView(R.layout.activity_main);
        TextView title = findViewById(R.id.title);
        findViewById(R.id.launch).setOnClickListener(v -> title.setText(R.string.ready));
    }
}
