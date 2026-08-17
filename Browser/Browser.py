# Simple Web Browser using PyQt5
from PyQt5.QtWidgets import(QApplication,QWidget,QVBoxLayout,QHBoxLayout,QTabWidget,
                               QLineEdit,QStatusBar,QPushButton,QAction,QFileDialog)
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtGui import QIcon
from PyQt5.QtCore import QUrl

# Main application
app = QApplication([])

# Main Window Setup
win = QWidget()
win.setWindowTitle("Simple Browser")
win.resize(1100, 700)
win.setWindowIcon(QIcon(r"C:\GUEST\my\git\mini project 2\Browser\icon.ico"))

layout = QVBoxLayout(win)
top = QHBoxLayout()

# URL bar
url_bar = QLineEdit()
top.addWidget(url_bar)

# Navigation buttons
go_btn = QPushButton("Go")
back_btn = QPushButton("<")
forward_btn = QPushButton(">")
home_btn = QPushButton("Home")
new_tab_btn = QPushButton("+ Tab")

# Add navigation buttons to the layout
for btn in [go_btn, back_btn, forward_btn, home_btn, new_tab_btn]:
    top.addWidget(btn)

layout.addLayout(top)

# Tabs widget
tabs = QTabWidget()
tabs.setTabsClosable(True)
layout.addWidget(tabs)

# Status bar for URL and notifications
status = QStatusBar()
layout.addWidget(status)

# Function to add a new tab with default or provided URL
def add_tab(url="https://www.google.com"):
    browser = QWebEngineView()
    
    # Update URL bar and status bar with the current URL
    browser.urlChanged.connect(lambda qurl: url_bar.setText(qurl.toString()))
    browser.urlChanged.connect(lambda qurl: status.showMessage(qurl.toString()))
    
    # Custom context menu for right-click actions
    def custom_context_menu(point):
        menu = browser.page().createStandardContextMenu()  # Get the default context menu
        data = browser.page().contextMenuData()  # Get the context data
        
        # If the user right-clicks on a valid link, add "Open Link in New Tab" option
        if data.linkUrl().isValid():
            action = QAction("Open Link in New Tab", browser)
            action.triggered.connect(lambda: add_tab(data.linkUrl().toString()))
            menu.addAction(action)

        # Show the context menu at the mouse position
        menu.exec_(browser.mapToGlobal(point))

    # Set context menu policy and connect the custom context menu
    browser.setContextMenuPolicy(3)  # Qt.CustomContextMenu
    browser.customContextMenuRequested.connect(custom_context_menu)

    # Add the browser to the tab widget and set the URL
    idx = tabs.addTab(browser, "New Tab")
    tabs.setCurrentIndex(idx)
    browser.setUrl(QUrl(url))

    # Add download functionality
    def on_download_requested(download):
        # 'download' is a QWebEngineDownloadItem; prompt user for save location, set path and accept to start download
        suggested = download.path() if download.path() else ""
        file_path, _ = QFileDialog.getSaveFileName(win, "Save File", suggested)
        if file_path:
            download.setPath(file_path)
            download.accept()
            print(f"Download: {download.path()}")
    # Connect download action to context menu
    browser.page().profile().downloadRequested.connect(on_download_requested)

    # show downlaod progressess in console
    def on_download_progress(received, total):
        if total > 0:
            percent = (received / total) * 100
            print(f"Download Progress: {percent:.2f}%") 
    browser.page().profile().downloadRequested.connect(lambda download: download.downloadProgress.connect(on_download_progress))

# Function to load the URL from the URL bar
def load_url():
    url = url_bar.text()
    if not url.startswith("https"):
        url = "https://" + url  # Add https:// if not present
    tabs.currentWidget().setUrl(QUrl(url))

# Navigation button functions
def go_back():
    tabs.currentWidget().back()

def go_forward():
    tabs.currentWidget().forward()

def go_home():
    tabs.currentWidget().setUrl(QUrl("https://www.google.com"))

# Function to close a tab
def close_tab(i):
    if tabs.count() > 1:
        tabs.removeTab(i)  # Remove the selected tab
    else:
        app.quit()  # Exit the application if this is the last tab

# Connect buttons to their respective functions
go_btn.clicked.connect(load_url)
back_btn.clicked.connect(go_back)
forward_btn.clicked.connect(go_forward)
home_btn.clicked.connect(go_home)
new_tab_btn.clicked.connect(lambda: add_tab())  # Create a new tab when clicked
tabs.tabCloseRequested.connect(close_tab)
url_bar.returnPressed.connect(load_url)  # Load URL when Enter is pressed

# Initialize with a default tab
add_tab()

# CSS for the application's appearance     
win.setStyleSheet("""
QWidget {
    background-color: black;         
    color: lightgrey;
    font-family: Arial;
    font-size: 15px;
}

QLineEdit {
    background-color: black; 
    border: 1px solid grey;
    border-radius: 5px;
    padding: 5px;
    color: white;
}

QPushButton {
    background-color: charcoal;
    border: 1px solid grey;
    border-radius: 5px;
    padding: 6px 10px;
    color: white;
}

QPushButton:hover {
    background-color: grey;
}

QTabWidget::pane {
    border: 1px solid grey;
    top: -1px;
}

QTabBar::tab {
    background: black;
    padding: 8px;
    border: 1px solid grey;
    border-top-left-radius: 4px;
    border-top-right-radius: 4px;
    margin-right: 2px;
}

QTabBar::tab:selected {
    background: royalblue; 
    color: white;
}

QStatusBar {
    background-color: black; 
    color: white;
    border-top: 1px solid grey;
}
""")

# Show the window
win.show()

# Run the application's event loop
app.exec_()