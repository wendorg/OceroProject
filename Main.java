package jp.ocero.shiome;
import android.webkit.WebView;
public class Main extends android.app.Activity {
    private WebView web;
    public void onCreate(android.os.Bundle state) {
        super.onCreate(state);
        web = new WebView(this);
        web.setOnApplyWindowInsetsListener((view, insets) -> {
            view.setPadding(insets.getSystemWindowInsetLeft(), insets.getSystemWindowInsetTop(),
                insets.getSystemWindowInsetRight(), insets.getSystemWindowInsetBottom());
            return insets;
        });
        web.getSettings().setJavaScriptEnabled(true);
        web.getSettings().setAllowFileAccess(false);
        setContentView(web);
        web.loadUrl("file:///android_asset/index.html");
    }
    protected void onDestroy() {
        web.destroy();
        super.onDestroy();
    }
}
