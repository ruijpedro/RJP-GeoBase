package pt.rjp.geobase;
import android.app.Activity;
import android.os.Bundle;
import android.widget.*;
public class MainActivity extends Activity {
 @Override public void onCreate(Bundle state) {
 super.onCreate(state);
 LinearLayout layout=new LinearLayout(this); layout.setOrientation(1); layout.setPadding(32,48,32,32);
 ImageView icon=new ImageView(this); icon.setImageResource(R.drawable.geobase); layout.addView(icon,new LinearLayout.LayoutParams(144,144));
 TextView title=new TextView(this); title.setText("RJP-GeoBase"); title.setTextSize(28); layout.addView(title);
 TextView status=new TextView(this); status.setText("0.1.0 — versão de testes\nCartografia e OTA ainda não integrados."); layout.addView(status);
 setContentView(layout);
 }
}