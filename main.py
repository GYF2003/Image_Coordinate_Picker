# -*- coding:utf-8 -*-

"""
@File     : main.py
@Time     : 2025/11/19
@Author   : mr_guo
@Function : 动态坐标拾取器 - 主程序入口
"""


import tkinter as tk
from tk_gui import CoordinatePickerApp

def main():
    """应用程序主入口"""
    root = tk.Tk()
    CoordinatePickerApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()