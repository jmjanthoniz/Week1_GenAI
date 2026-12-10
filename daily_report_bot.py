import pyautogui
import pyperclip
import webbrowser
import time
from datetime import datetime
from openpyxl import Workbook
from datetime import datetime

wb = Workbook()
ws = wb.active

# Get the current date and time for the report.
now = datetime.now()
timestamp = now.strftime("%Y-%m-%d %H:%M:%S")
today = now.strftime("%Y-%m-%d")

# Open the news page and wait for it to load.
webbrowser.open("https://www.bbc.com/news")
time.sleep(10)

# Select a section of the page and copy it to the clipboard.
pyautogui.moveTo(600, 300)
pyautogui.dragTo(1000, 300, duration=1)
pyautogui.hotkey('ctrl', 'c')
time.sleep(1)

# Read the copied text from the clipboard.
headline = pyperclip.paste()

# Open Google Sheets and create a new spreadsheet.
webbrowser.open("https://sheets.google.com")
time.sleep(7)
webbrowser.open("https://docs.google.com/spreadsheets/create")
time.sleep(7)

# Rename the spreadsheet using today's date.
pyautogui.click(250, 100)
pyautogui.hotkey('ctrl', 'a')
pyautogui.write(f"daily_report_{today}", interval=0.05)

# Enter column headings in the first row.
pyautogui.click(300, 250)
pyautogui.write("Date & Time")
pyautogui.press("tab")
pyautogui.write("Headline")
pyautogui.press("tab")
pyautogui.write("Comment")
pyautogui.press("enter")

# Enter the report date, copied headline, and status comment.
pyautogui.write(timestamp)
pyautogui.press("tab")
pyautogui.write(headline[:80])
pyautogui.press("tab")
pyautogui.write("Daily status generated automatically by the bot.")

# Save a screenshot of the current screen using today's date in the filename.
screenshot_name = (f"daily_report_{today}.png")
pyautogui.screenshot(screenshot_name)

ws.append(["Date & Time", "Headline", "Comment"])

ws.append([
    datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    headline,
    "Daily status generated automatically"
])

filename = f"daily_report_{datetime.now().strftime('%Y-%m-%d')}.xlsx"

wb.save(filename)

print(f"Saved: {filename}")