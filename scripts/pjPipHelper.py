#pjPipHelper.py
import pj
import pjTkInter as tk
import pjSound as sound
from logStdErr import logStdErrClass
lse=logStdErrClass()
lse.setProjectName("pjCommandLineTools")
lse.errToFile()
####
import pip
####
def truncateOutFilePath() :
  try:
    import sys
    import os
    sys.stdout.seek(0, os.SEEK_SET)
    f = open(lse.outFilePath, 'w')
    for i in range(0,10) :
      f.write("\n")
    f.close()
    sys.stdout.seek(0, os.SEEK_SET)
  except IOError:
    pass

####
def displayPipListResult():
  tk.title( "\n" )
  f = open(lse.outFilePath, 'r', encoding='UTF-8')
  dataList = f.readlines()
  f.close()
  tempStr = ""
  for i in range(0, len(dataList) ) :
    tempStr += dataList[ i ] + "\n"
  tk.appendTitleLabel( tempStr )
###
def displayPipListResultOld():
  maxLineNumber=9
  f = open(lse.outFilePath, 'r', encoding='UTF-8')
  dataList = f.readlines()
  f.close()
  tempStr = ""
  if len(dataList) <= maxLineNumber :
    for i in range(0, len(dataList) ) :
      tempStr += dataList[ i ]
  else :
    for i in range(len(dataList)-maxLineNumber, len(dataList)) :
      tempStr += dataList[ i ]
  try :
    tk.title( tempStr )
  except ValueError as e :
    pass

####
def displayPipList(pkgName):
  f = open(lse.outFilePath, 'r', encoding='UTF-8')
  dataList = f.readlines()
  f.close()
  tempStr = ""
  tempStr += dataList[ 0 ]
  tempStr += dataList[ 1 ]
  for i in range(0, len(dataList) ) :
    if dataList[ i ].find( pkgName ) != -1 :
      tempStr += dataList[ i ]
  try :
    tk.title( tempStr )
  except ValueError as e :
    pass

####
def uninstall(pkgName) :
  import pip
  ##pj.pyBytesMain(4,"-m","pip","uninstall", pkgName )
  pip.main(['uninstall', '-y',  pkgName])
  displayPipListResult()
##pip.main(['uninstall', '-y',  'examplePackageYassun'])

####
def install(pkgName) :
  import pip
  ###pj.pyBytesMain(4,"-m","pip","install", pkgName )
  pip.main(['install', '--force-reinstall',  '--upgrade', pkgName])
  displayPipListResult()
  ##pip.main(['install', '--force-reinstall',  '--upgrade', 'examplePackageYassun'])
  ##from examplePackageYassun import example

####
def installToTargetDir(pkgName, targetDir) : ##YassunAdd;2026-0926;
  lse.print(f"installToTargetDir(),pkgName;{pkgName},targetDir;{targetDir}")
  import pip
  ###pj.pyBytesMain(4,"-m","pip","install", pkgName )
  pip.main(['install', '--force-reinstall',  '--upgrade', pkgName, '--target', targetDir])
  displayPipListResult()
  ##pip.main(['install', '--force-reinstall',  '--upgrade', 'examplePackageYassun'])
  ##from examplePackageYassun import example

####
def list() :
  import pip
  pip.main(['list'])
  displayPipListResult()

####
def listPkg(pkgName) :
  import pip
  pip.main(['list'])
  displayPipList(pkgName)
##pip.main(['show', 'examplePackageYassun'])
##pkgName = 'examplePackageYassun'
##displayPipList(pkgName)

def pipHelper(line) :
  truncateOutFilePath()
  command="pip install "
  if line.startswith(command) :
    commandLength = len(command)
    lineLength = len(line)
    pkgName=line[ (-1)*(lineLength-commandLength):]
    if "--target" in pkgName  : ##YassunAdd;2026-0926;
      result = pkgName.split("--target")
      pkgName = result[0].strip()
      targetDir = result[1].strip()
      installToTargetDir(pkgName,targetDir)
    elif not "--target" in pkgName and "-t" in pkgName  : ##YassunAdd;2026-0926;
      result = pkgName.split("-t")
      pkgName = result[0].strip()
      targetDir = result[1].strip()
      installToTargetDir(pkgName,targetDir)
    else :
      install(pkgName)
    displayPipListResult()
  command="pip uninstall "
  if line.startswith(command) :
    commandLength = len(command)
    lineLength = len(line)
    pkgName=line[ (-1)*(lineLength-commandLength):]
    uninstall(pkgName)
    displayPipListResult()
  command="pip listPkg "
  if line.startswith(command) :
    commandLength = len(command)
    lineLength = len(line)
    pkgName=line[ (-1)*(lineLength-commandLength):]
    listPkg(pkgName)
  command="pip list"
  if line == command :
    list()
  pj.setInputPromptLabelStr("Enter pip Command with Args.")
  pj.setInputResultLabelStr("pip")