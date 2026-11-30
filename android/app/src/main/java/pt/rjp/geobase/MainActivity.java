package pt.rjp.geobase;
import android.app.Activity;
import android.os.Bundle;
import android.widget.*;
import org.json.*;
import java.io.*;
public class MainActivity extends Activity {
 @Override public void onCreate(Bundle state) {
 super.onCreate(state);
 ScrollView scroll=new ScrollView(this);
 LinearLayout layout=new LinearLayout(this); layout.setOrientation(1); layout.setPadding(32,48,32,32); scroll.addView(layout);
 ImageView icon=new ImageView(this); icon.setImageResource(R.drawable.geobase); layout.addView(icon,new LinearLayout.LayoutParams(144,144));
 TextView title=new TextView(this); title.setText("RJP-GeoBase"); title.setTextSize(28); layout.addView(title);
 add(layout,"Catálogo nacional • fontes oficiais");
 try(InputStream in=getAssets().open("national-sources.json")){
 ByteArrayOutputStream buffer=new ByteArrayOutputStream(); byte[] bytes=new byte[4096]; int n; while((n=in.read(bytes))!=-1)buffer.write(bytes,0,n);
 JSONArray sources=new JSONObject(buffer.toString("UTF-8")).getJSONArray("sources");
 for(int i=0;i<sources.length();i++){JSONObject s=sources.getJSONObject(i);add(layout,s.getString("id")+" · "+s.optString("provider")+"\n"+s.optString("region")+" · "+s.optString("status")+"\nDados offline: não importados");}
 }catch(Exception e){add(layout,"Catálogo indisponível");}
 setContentView(scroll);
 }
 private void add(LinearLayout layout,String value){TextView t=new TextView(this);t.setText(value);t.setTextSize(16);t.setPadding(0,16,0,16);layout.addView(t);}
}