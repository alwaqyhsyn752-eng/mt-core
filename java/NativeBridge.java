package com.mikrotikcinematicapp;
import com.facebook.react.bridge.*;
import com.chaquo.python.PyObject;
import com.chaquo.python.Python;
import com.chaquo.python.android.AndroidPlatform;

public class NativeBridge extends ReactContextBaseJavaModule {
    static { System.loadLibrary("native-lib"); }
    public NativeBridge(ReactApplicationContext context) {
        super(context);
        if (!Python.isStarted()) Python.start(new AndroidPlatform(context));
    }
    @Override public String getName() { return "NativeBridge"; }
    @ReactMethod
    public void runPythonEngine(String url, String prefix, String suffix, String digits, String attempts, Promise promise) {
        try {
            PyObject module = Python.getInstance().getModule("finder_core");
            PyObject result = module.callAttr("run_tool", url, prefix, suffix, digits, attempts);
            promise.resolve(result.toString());
        } catch (Exception e) { promise.reject("PY_ERROR", e); }
    }
    private native String checkCpp();
}
