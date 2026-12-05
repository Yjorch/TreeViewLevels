# TreeViewLevels
Utility for FreeCAD that adds commands to collapse or expand the active document in Tree View to predefined levels.

<img width="317" height="65" alt="image" src="https://github.com/user-attachments/assets/0cef4468-215c-4e30-aaf8-68528f8648e6" />


* TreeView Level 1 → Show first nested level
* TreeView Level 2 → Show second nested level
* TreeView Level 3 → Show third level
* TreeView Level 4 → Show fourth level
* TreeView Expand All → Expand all the levels in the treeview

## Installation

1. Download the repository as a ZIP file: (Code → Download ZIP)
2. Extract the ZIP file.
3. Open the extracted folder "TreeViewLevels-main"
4. Inside, there is another folder with the same name called "TreeViewLevels-main" Copy this folder
   to your **Freecad/Mod** directory:

#### Windows
%APPDATA%\FreeCAD\<version>\Mod\
Example:
C:\Users\<username>\AppData\Roaming\FreeCAD\v26-3\Mod\
#### Linux
~/.local/share/FreeCAD/Mod/

4. Restart FreeCAD.
5. In FreeCad, Open:Tools → Customize → Toolbars
6. Create a new toolbar, preferably under "Global" and assign it a name (e.g., TreeView Levels). 
7. Look for the commands "Level" and "All" as shown in the image
<img width="646" height="653" alt="image" src="https://github.com/user-attachments/assets/e627ef74-cfb8-4271-9424-c68bad34547e" />

8. Select the created toolbar and add those commands to it.
9. (Change the workbench to force Freecad to update)
10. Select your new toolbar under the View tab in the upper menu → Toolbars
