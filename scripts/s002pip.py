#s002pip.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("pjCommandLineTools")
lse.errToFile()
###
def printException(e) :
  lse.printExc(e)
def printStr(anyStr) :###AvoidNameConflicts;;
  lse.printStr(anyStr)
####
tk.updateMainLabel("In order to Use PyPI, you Need to Connect Internet.")
tk.title("Pip Command with Args. Now you Can Use Three Commands Below.\n" + "pip list[Enter]\n" + "pip install pkgName[Enter]\n" + "pip uninstall pkgName[Enter]\n" + "and One More Thing,\n" + "pip listPkg pkgName[Enter]\n" + "'cause there're Only Small Number Of Lines to list some of packages.\n" )
### for Testing;;
## 'pip install git+' executes 'git clone -q'; but iOS doesNot support processes;;YassunAdd;2026-0926;
clList = [
"pip install git+https://github.com/yassunbluelightning/test-repo\n",

"pip install git+https://github.com/yassunbluelightning/test-repo -t " + lse.sandBoxDocumentsPath + "/test-repo\n",

"pip install git+https://github.com/yassunbluelightning/test-repo --target " +  lse.sandBoxDocumentsPath + "/test-repo\n",

"pip install examplePackageYassun\n",

"pip install examplePackageYassun --target " +  lse.sandBoxDocumentsPath + "/examplePackageYassun\n",

"pip uninstall examplePackageYassun\n",
"pip list\n",
"pip listPkg examplePackageYassun\n"
]
try :
  f = open(lse.clHistoryFilePath, "a" )
  for i in range( 0, len(clList) ) :
    f.write( clList[ i ] )
  f.close()
except Exception as e :
  printException(e)
####
pj.loadCommandLineHistory()
pj.changeFromGamePadToEnglishKey()
pj.changeEnglishKeyToAbc()
####pj.changeTitleLabelToReplMode()##YassunRemoved;2026-1003;
pj.setIntegratedEnterKeyApp(-1)
pj.setAppendTitleLabelApp(-1)
pj.setEveryTimeInputResultClearApp(1)
import pip
from pjPipHelper import *
pj.setPipCommandLineApp(1)
####pj.moveInputFieldToBottom()##YassunRemoved;2026-1006;;
pj.setInputPromptLabelStr("Enter pip Command with Args.")
pj.setInputResultLabelStr("pip")
###
def gameLoop():
    noope=0 # Replace with your Code.
###
def keyPress(eventKeySym) :
  if eventKeySym == "ControlC" :
    tk.updateMainLabel("eventKeySym:" + eventKeySym)
###
tk.startTimerFunctionAfter("pjCommandLineTools:s002pip.gameLoop", 0.1)

tk.bindKeyPressFunction("pjCommandLineTools:s002pip.keyPress")
