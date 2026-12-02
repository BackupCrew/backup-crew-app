package com.cheyennegaller.backupcrew;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

// Capacitor 8 passes the system bar sizes to the web page (--safe-area-inset-*).
// ThemeColorPlugin keeps the strips behind the system bars the same color as Night ops.
public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(ThemeColorPlugin.class);
        super.onCreate(savedInstanceState);
    }
}
