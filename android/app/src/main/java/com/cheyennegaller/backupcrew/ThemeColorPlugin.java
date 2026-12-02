package com.cheyennegaller.backupcrew;

import android.content.res.Configuration;
import android.graphics.Color;
import android.view.View;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

// Paints the strips behind the clock and the bottom bar the same color as the app,
// so Night ops doesn't leave a white status bar on phones where Android draws those strips.
@CapacitorPlugin(name = "ThemeColor")
public class ThemeColorPlugin extends Plugin {

    private Integer lastColor = null;

    @PluginMethod
    public void setBackground(PluginCall call) {
        String hex = call.getString("color");
        try {
            lastColor = Color.parseColor(hex);
        } catch (Exception e) {
            call.reject("Bad color: " + hex);
            return;
        }
        apply();
        call.resolve();
    }

    private void apply() {
        if (lastColor == null || getActivity() == null) return;
        final int color = lastColor;
        final View decor = getActivity().getWindow().getDecorView();
        // post() so this runs after Capacitor's SystemBars resets the background
        decor.post(() -> decor.setBackgroundColor(color));
    }

    @Override
    protected void handleOnResume() {
        super.handleOnResume();
        apply();
    }

    @Override
    protected void handleOnConfigurationChanged(Configuration newConfig) {
        super.handleOnConfigurationChanged(newConfig);
        apply();
    }
}
