#include <jni.h>
#include <string>
extern "C" JNIEXPORT jstring JNICALL
Java_com_mikrotikcinematicapp_NativeBridge_checkCpp(JNIEnv* env, jobject) {
    return env->NewStringUTF("C++ Engine Ready");
}
