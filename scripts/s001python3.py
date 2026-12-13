#s001python3.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("pjCommandLineTools")
lse.errToFile()
###
import os
##lse.print("PYTHONHOME:"+os.environ.get("PYTHONHOME"))
##lse.print("PYTHONPATH:"+os.environ.get("PYTHONPATH"))
##lse.print("PATH:"+os.environ.get("PATH"))
###
import sys
tk.title(f"CPython {sys.version}\n" +
  'Type "help", "copyright", "credits" or "license" for more information.' + '\n')
###
try :
  noop=0 # replace with your Code.
  ###import _multiarray_umath as np
  ###lse.print("before import numpy as np")
  ##import numpy as np
  ###lse.print("after import numpy as np")
  ##lse.print("numpy "+np.version.version+"\n")
  ##import pjLinAlg as la
  ##import matplotlib.pyplot as plt
except Exception as e :
  lse.printExc(e)
### for Testing;;
clList = [
"s=input('?')\n",
"t=input('?')\n",
"def add(m,n) :\n",
"  return m+n\n",
"add(9,14)\n",
"lse.print('King Jesus')\n",
"from pjNumPyReplacement import numpy as np\n",
"x=np.array([[1,2],[3,4]])\n",
"y=np.array([[5,6],[7,8]])\n",
"lse.print('x@y:'+str(x@y))\n",
"lse.sandBoxProjDirPath\n",
"lse.errFilePath\n",
"a=np.array([1,2])\n",
"b=np.array([2,3])\n",
"dist=np.linalg.norm(b-a)\n",
"np.diag(x,0)\n",
"y=la.inv(x)\n",
#####"arr=np.random.randn(3, 3)\n",
###"f = np.polynomial.Polynomial([1,2,1])\n",
###"f.roots()",
]
try :
  f = open(lse.clHistoryFilePath, "a" )
  for i in range( 0, len(clList) ) :
    f.write( clList[ i ] )
  f.close()
except Exception as e :
  lse.printExc(e)
####
pj.loadCommandLineHistory()
pj.changeFromGamePadToEnglishKey()
pj.changeEnglishKeyToAbc()
####pj.changeTitleLabelToReplMode()##YassunRemoved;2026-1003;
pj.setIntegratedEnterKeyApp(-1)
pj.setAppendTitleLabelApp(1)
pj.setEveryTimeInputResultClearApp(1)
####pj.moveInputFieldToBottom()##YassunRemoved;2026-1006;;
####
class pjREPL :
  ####
  def __init__(self) :
    self.inputNormal = 1
    self.inputFunction = 2
    self.inputMultiLine = 3
    self.inputMode = self.inputNormal
    self.tempStr = ""
    self.eventKeySym = ""
    self.input(">>>")
  ####
  def input(self,promptStr) :
    pj.setInputPromptLabelStr(promptStr)
  ####
  def keyPress(self, eventKeySym) :
    self.eventKeySym = eventKeySym
  ####
  def gameLoop(self):
    if self.inputMode == self.inputNormal :
      self.procNormal()
    elif self.inputMode == self.inputFunction :
      self.procInputFunction()
    elif self.inputMode == self.inputMultiLine :
      self.procMultiLine()
  ####
  def procNormal(self) :
    tk.updateMainLabel("inputNormal")
    if self.eventKeySym == "Enter" :
      line = pj.getInputResult()
      self.eventKeySym = ""
      pj.setInputResultLabelStr("")
      if line[-1:] != ":" and line.find('input(') == -1 :
        self.eval( line )
        self.inputMode = self.inputNormal
        self.input(">>>")
        return
      elif line[-1:] == ":" :
        self.tempStr = line
        self.inputMode = self.inputMultiLine
        self.input("...")
        return
      elif line.find('input(') != -1 :
        linePos = line.find('input(')
        self.leftPart = line[:linePos]
        self.rightPart = line[linePos:]
        auditHook = self.getAuditHook(self.rightPart)
        tk.updateMainLabel(f"leftPart;{self.leftPart}\nrightPart;{self.rightPart}\nauditHook;{auditHook}")
        self.input(auditHook)
        self.eventKeySym = ""
        self.tempStr = ""
        self.inputMode = self.inputFunction
        return
    elif self.eventKeySym == "ControlC" :
      self.eventKeySym = ""
      pj.setInputResultLabelStr("")
      self.tempStr = ""
      self.inputMode = self.inputNormal
      lse.print("KeyboardInterrupt")
      self.input(">>>")
      return
  ####
  def getAuditHook(self, line) :
    auditHook = ""
    try :
      sys.stdin.seek(0, os.SEEK_SET) ##BeforeAuditHook;;
      _ = eval( line ) ##process as Local Variables();;
      auditHook = pj.getAuditHookInputPrompt()
      return auditHook
    except Exception as e :
      lse.printExc(e)
    return auditHook
  ####
  def procInputFunction(self) :
    ####tk.updateMainLabel("inputFunction")
    if self.eventKeySym == "Enter" :
      line = pj.getInputResult()
      self.tempStr = self.leftPart + line
      self.eval( self.tempStr )
      self.eventKeySym = ""
      self.tempStr = ""
      pj.setInputResultLabelStr("")
      self.inputMode = self.inputNormal
      self.input(">>>")
      return
    elif self.eventKeySym == "ControlC" :
      self.eventKeySym = ""
      pj.setInputResultLabelStr("")
      self.tempStr = ""
      self.leftPart = ""
      self.rightPart = ""
      self.auditHook = ""
      self.inputMode = self.inputNormal
      lse.print("KeyboardInterrupt")
      self.input(">>>")
      return
  ####
  def procMultiLine(self) :
    tk.updateMainLabel("inputMultiLine")
    if self.eventKeySym == "Enter" :
      line = pj.getInputResult()
      self.eventKeySym = ""
      pj.setInputResultLabelStr("")
      if line == "" :
        self.eval( self.tempStr )
        self.tempStr = ""
        self.inputMode = self.inputNormal
        self.input(">>>")
        return
      else :
        self.tempStr += "\n" + line
        return
    elif self.eventKeySym == "ControlC" :
      self.eventKeySym = ""
      pj.setInputResultLabelStr("")
      self.tempStr = ""
      self.inputMode = self.inputNormal
      lse.print("KeyboardInterrupt")
      self.input(">>>")
      return
  ####
  def eval(self, line) :
    self.evalStatus = 0
    try :
      _ = eval( line, globals() )###EVAL1
      tk.appendTitleLabel(str(_) + "\n" )
      self.evalStatus = 1
    except Exception as e :
      pass
    if self.evalStatus == 0 :
      try :
        exec( line, globals() )
        tk.appendTitleLabel("Statement Succeeded." + "\n" )
      except Exception as e :
        lse.printExc(e)
  ####
####
repl = pjREPL()
###
tk.startTimerFunctionAfter("pjCommandLineTools:s001python3.repl.gameLoop", 0.1)

tk.bindKeyPressFunction("pjCommandLineTools:s001python3.repl.keyPress")
