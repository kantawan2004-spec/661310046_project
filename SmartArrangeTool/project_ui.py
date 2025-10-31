import json
import os
import maya.cmds as cmds
from PySide2 import QtWidgets, QtCore, QtGui

from SmartArrangeTool.project_util import maya_main_window

# -------------------------------
# คลาสหลัก SmartArrangePanel
# -------------------------------
class SmartArrangePanel(QtWidgets.QDialog):
    def __init__(self, parent=maya_main_window()):
        super(SmartArrangePanel, self).__init__(parent)
        self.setWindowTitle("Object Locator")
        self.setWindowFlags(self.windowFlags() ^ QtCore.Qt.WindowContextHelpButtonHint)

        self.object_data = {}

        self.create_widgets()
        self.create_layout()
        self.create_connections()
        self.resize(500, 500)

    # -------------------------------
    # ฟังก์ชันสร้างปุ่มสไตล์เดียวกัน
    # -------------------------------
    def create_styled_button(self, text, is_enter=False):
        btn = QtWidgets.QPushButton(text)
        if is_enter:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #ffb556, stop:1 #cc4e01);
                    color: white;
                    border-radius: 10px;
                    font-size: 10px;
                    padding: 8px 14px;
                    font-family: monospace;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #5eb9ff, stop:1 #1a4eff);
                }
                QPushButton:pressed {
                    background-color: navy;
                }
            """)
        else:
            btn.setStyleSheet("""
                QPushButton {
                    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0 #5eb9ff, stop:1 #1a4eff);
                    color: white;
                    border-radius: 10px;
                    font-size: 10px;
                    padding: 8px 14px;
                    font-family: monospace;
                    font-weight: bold;
                }
                QPushButton:hover {
                    background-color: qlineargradient(x1:0, y1:0, x2:1, y2:1, stop:0  #ffb556, stop:1 #cc4e01);
                }
                QPushButton:pressed {
                    background-color: #0d2d87;
                }
            """)
        return btn

    # -------------------------------
    # วิดเจ็ตทั้งหมด
    # -------------------------------
    def create_widgets(self):
        self.title_label = QtWidgets.QLabel("SMARTARRANGE PANEL")
        self.title_label.setAlignment(QtCore.Qt.AlignCenter)
        self.title_label.setStyleSheet("font-size:20px; font-weight:bold; padding:8px; color:orange;")

        self.hint_label = QtWidgets.QLabel("Select objects and click 'Save Position'")
        self.hint_label.setAlignment(QtCore.Qt.AlignCenter)
        self.hint_label.setStyleSheet("padding-bottom: 6px; color:white;")

        self.search_box = QtWidgets.QLineEdit()
        self.search_box.setPlaceholderText("Search...")
        self.search_box.setStyleSheet("padding:6px; font-size:12px;")

        self.enter_btn = self.create_styled_button("Enter", is_enter=True)
        self.save_pos_btn = self.create_styled_button("+ SAVE POSITION +")
        self.how_to_use_btn = self.create_styled_button("+ HOW TO USE +")
        self.show_all_btn = self.create_styled_button("+ SHOW ALL +")
        self.clear_btn = self.create_styled_button("+ CLEAR LIST +")
        self.save_json_btn = self.create_styled_button("+ SAVE JSON +")
        self.load_json_btn = self.create_styled_button("+ LOAD JSON +")

        self.list_widget = QtWidgets.QTreeWidget()
        self.list_widget.setColumnCount(4)
        self.list_widget.setHeaderLabels(["Name", "X", "Y", "Z"])
        self.list_widget.setAlternatingRowColors(False)
        self.list_widget.setStyleSheet("""
            QTreeWidget {
                background-color: #222;
                color: white;
                font-size: 12px;
                font-family: Consolas, monospace;
            }
            QTreeWidget::item {
                padding: 6px 10px;
            }
            QHeaderView::section {
                background-color: #333;
                color: orange;
                font-weight: bold;
                padding: 6px 10px;
                border: none;
            }
        """)
        header = self.list_widget.header()
        header.setSectionResizeMode(QtWidgets.QHeaderView.ResizeToContents)
        header.setStretchLastSection(False)

        self.footer = QtWidgets.QLabel("661310046 KANTAWAN SKUNA")
        self.footer.setAlignment(QtCore.Qt.AlignCenter)
        self.footer.setStyleSheet("font-size:11px; color:orange; font-weight:bold; padding-top:6px;")

    # -------------------------------
    # Layout
    # -------------------------------
    def create_layout(self):
        main_layout = QtWidgets.QVBoxLayout(self)
        main_layout.setSpacing(6)
        main_layout.setContentsMargins(8, 8, 8, 8)

        main_layout.addWidget(self.title_label)
        main_layout.addWidget(self.hint_label)

        search_layout = QtWidgets.QHBoxLayout()
        search_layout.addWidget(self.search_box)
        search_layout.addWidget(self.enter_btn)
        main_layout.addLayout(search_layout)

        row1 = QtWidgets.QHBoxLayout()
        row1.addWidget(self.save_pos_btn)
        row1.addWidget(self.how_to_use_btn)
        main_layout.addLayout(row1)

        row2 = QtWidgets.QHBoxLayout()
        row2.addWidget(self.show_all_btn)
        row2.addWidget(self.clear_btn)
        main_layout.addLayout(row2)

        row3 = QtWidgets.QHBoxLayout()
        row3.addWidget(self.save_json_btn)
        row3.addWidget(self.load_json_btn)
        main_layout.addLayout(row3)

        main_layout.addWidget(self.list_widget, 1)
        main_layout.addWidget(self.footer)

    # -------------------------------
    # Connections
    # -------------------------------
    def create_connections(self):
        self.enter_btn.clicked.connect(self.search_object)
        self.show_all_btn.clicked.connect(self.show_all_objects)
        self.save_pos_btn.clicked.connect(self.save_position)
        self.clear_btn.clicked.connect(self.clear_list)
        self.save_json_btn.clicked.connect(self.save_json)
        self.load_json_btn.clicked.connect(self.load_json)
        self.how_to_use_btn.clicked.connect(self.show_how_to_use)
        self.list_widget.itemClicked.connect(self.select_object_in_maya)

    # -------------------------------
    # ฟังก์ชันหลัก
    # -------------------------------
    def search_object(self):
        keyword = self.search_box.text()
        if not keyword:
            return
        objs = cmds.ls("*{}*".format(keyword), type="transform")
        self.list_widget.clear()
        for obj in objs:
            pos = cmds.xform(obj, q=True, ws=True, t=True)
            pos = [round(p, 4) for p in pos]
            item = QtWidgets.QTreeWidgetItem([obj, str(pos[0]), str(pos[1]), str(pos[2])])
            self.list_widget.addTopLevelItem(item)
        self.colorize_list()

    def show_all_objects(self):
        objs = cmds.ls(type="transform")
        self.list_widget.clear()
        for obj in objs:
            pos = cmds.xform(obj, q=True, ws=True, t=True)
            pos = [round(p, 4) for p in pos]
            item = QtWidgets.QTreeWidgetItem([obj, str(pos[0]), str(pos[1]), str(pos[2])])
            self.list_widget.addTopLevelItem(item)
        self.colorize_list()

    def save_position(self):
        selection = cmds.ls(sl=True)
        if not selection:
            cmds.warning("No object selected.")
            return
        for obj in selection:
            pos = cmds.xform(obj, q=True, ws=True, t=True)
            self.object_data[obj] = pos
        self.update_list()

    def clear_list(self):
        self.object_data.clear()
        self.list_widget.clear()

    def save_json(self):
        file_path, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Save JSON",
            os.path.join(cmds.internalVar(userAppDir=True), "object_positions.json"),
            "JSON Files (*.json)"
        )
        if not file_path:
            return
        try:
            with open(file_path, "w") as f:
                json.dump(self.object_data, f, indent=4)
            cmds.inViewMessage(amg="Saved JSON → {}".format(file_path), pos="midCenter", fade=True)
        except Exception as e:
            cmds.warning("Failed to save JSON: {}".format(e))

    def load_json(self):
        file_path, _ = QtWidgets.QFileDialog.getOpenFileName(
            self, "Load JSON",
            cmds.internalVar(userAppDir=True),
            "JSON Files (*.json)"
        )
        if not file_path:
            return
        try:
            with open(file_path, "r") as f:
                self.object_data = json.load(f)
            for obj, pos in self.object_data.items():
                if cmds.objExists(obj):
                    cmds.xform(obj, ws=True, t=pos)
            self.update_list()
            cmds.inViewMessage(amg="Loaded JSON → {}".format(file_path), pos="midCenter", fade=True)
        except Exception as e:
            cmds.warning("Failed to load JSON: {}".format(e))

    def update_list(self):
        self.list_widget.clear()
        for obj, pos in self.object_data.items():
            pos = [round(p, 4) for p in pos]
            item = QtWidgets.QTreeWidgetItem([obj, str(pos[0]), str(pos[1]), str(pos[2])])
            self.list_widget.addTopLevelItem(item)
        self.colorize_list()

    def colorize_list(self):
        orange = QtGui.QColor(255, 165, 0)
        cyan = QtGui.QColor(0, 255, 255)
        for i in range(self.list_widget.topLevelItemCount()):
            item = self.list_widget.topLevelItem(i)
            color = cyan if i % 2 == 0 else orange
            for c in range(4):
                item.setForeground(c, color)

    def select_object_in_maya(self, item):
        obj_name = item.text(0)
        if cmds.objExists(obj_name):
            cmds.select(obj_name, r=True)

    def show_how_to_use(self):
        QtWidgets.QMessageBox.information(
            self, "How to use",
            "1. เลือกวัตถุใน Maya แล้วกด 'Save Position' เพื่อบันทึกพิกัด\n"
            "2. ใช้ช่อง Search หรือปุ่ม Enter เพื่อค้นหาวัตถุ\n"
            "3. กด 'Show All' เพื่อแสดงวัตถุทั้งหมด\n"
            "4. กด 'Clear List' เพื่อล้างรายการ\n"
            "5. ใช้ 'Save JSON' / 'Load JSON' เพื่อบันทึกหรือโหลดข้อมูล"
        )

# -------------------------------
# แสดง UI
# -------------------------------
def show_ui():
    for w in maya_main_window().findChildren(SmartArrangePanel):
        w.close()
    dlg = SmartArrangePanel()
    dlg.show()
    return dlg
