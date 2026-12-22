欢迎使用funcal喵

funcal是一个用于计算复数域初等函数问题的高精度python计算包喵

请先运行install.bat文件以安装funcal喵(确保你安装了python-3.8及以上版本喵)

安装完成后即可在python文件中调用本包喵

本包的核心为cal()函数,使用时:

import funcal 或 from funcal import cal

一下为一些用例:

-funcal.cal(1 + 1) >>> 2

-funcal.cal("e^(pi*i)") >>> -1

-funcal.cal("i^i", 10) >>> 0.2078795764

-funcal.cal("1.5!", 20) >>> "1.32934038817913702047"

-funcal.cal("ln(-1)") >>> 3.142j

-funcal.cal( (4 / 14), 0, Ture ) >>> "2/7"



Welcome to use "funcal"

"funcal" is a high-precision mathematical pip to solve the junior function issue on the complex number plane

Please run the "install.bat" to install this pip (and ensure you have already installed python-3.8 or higher version)

You can use "funcal" in python files by import funcal

The cal() function is the core of "funcal",you should:

"import funcal" or "from funcal import cal" to use it

Here`re some instantiations:

-funcal.cal(1 + 1) >>> 2

-funcal.cal("e^(pi*i)") >>> -1

-funcal.cal("i^i", 10) >>> 0.2078795764

-funcal.cal("1.5!", 20) >>> "1.32934038817913702047"

-funcal.cal("ln(-1)") >>> 3.142j

-funcal.cal( (4 / 14), 0, Ture ) >>> "2/7"