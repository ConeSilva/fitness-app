from kivy.app import App
from kivy.uix.widget import Widget
from kivy.uix.boxlayout import BoxLayout
from kivy.core.window import Window
from kivy.clock import Clock
from android.runnable import run_on_ui_thread # type: ignore
from jnius import autoclass
import threading
import subprocess
import time
import os
import sys

# Android WebView imports
WebView = autoclass('android.webkit.WebView')
WebViewClient = autoclass('android.webkit.WebViewClient')
LayoutParams = autoclass('android.view.ViewGroup$LayoutParams')
LinearLayout = autoclass('android.widget.LinearLayout')
PythonActivity = autoclass('org.kivy.android.PythonActivity')

class DjangoServerThread(threading.Thread):
    def __init__(self, django_path):
        super().__init__(daemon=True)
        self.django_path = django_path
        
    def run(self):
        """Start Django development server"""
        os.chdir(self.django_path)
        
        # Set Django settings module
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'fitnessDeZero.settings')
        
        # Start Django
        subprocess.call([
            sys.executable,
            'manage.py',
            'runserver',
            '127.0.0.1:8000',
            '--noreload',
            '--insecure'  # Serve static files without collectstatic
        ])

class WebViewWidget(Widget):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.webview = None
        Clock.schedule_once(self.create_webview, 0)
    
    @run_on_ui_thread
    def create_webview(self, *args):
        """Create Android WebView on UI thread"""
        # Get activity
        activity = PythonActivity.mActivity
        
        # Create WebView
        self.webview = WebView(activity)
        self.webview.getSettings().setJavaScriptEnabled(True)
        self.webview.getSettings().setDomStorageEnabled(True)
        self.webview.getSettings().setDatabaseEnabled(True)
        
        # Set WebView client
        self.webview.setWebViewClient(WebViewClient())
        
        # Load URL
        self.webview.loadUrl('http://127.0.0.1:8000')
        
        # Add to layout
        layout = LinearLayout(activity)
        layout.setOrientation(LinearLayout.VERTICAL)
        layout_params = LayoutParams(
            LayoutParams.MATCH_PARENT,
            LayoutParams.MATCH_PARENT
        )
        layout.addView(self.webview, layout_params)
        activity.setContentView(layout)

class FitnessApp(App):
    def build(self):
        # Get path to bundled Django app
        if hasattr(sys, '_MEIPASS'):
            # PyInstaller path
            django_path = os.path.join(sys._MEIPASS, 'fitnessDeZero')
        else:
            # Development path
            django_path = os.path.join(os.path.dirname(__file__), 'fitnessDeZero')
        
        print(f"Django path: {django_path}")
        
        # Start Django server
        django_thread = DjangoServerThread(django_path)
        django_thread.start()
        
        # Wait for server to start
        time.sleep(3)
        print("Django server started")
        
        # Create WebView widget
        return WebViewWidget()

if __name__ == '__main__':
    FitnessApp().run()