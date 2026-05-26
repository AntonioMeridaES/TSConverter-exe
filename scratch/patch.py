# -*- coding: utf-8 -*-
import re, sys

def patch_file(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Imports
    content = content.replace('from PyQt5.QtCore import Qt\n', 'from PyQt5.QtCore import Qt, QSize\nimport qtawesome as qta\n')
    
    # Emojis in buttons
    content = content.replace('QPushButton("âž• AÃ±adir")', 'QPushButton(" AÃ±adir")\n        btn_add.setIcon(qta.icon(\'mdi.plus\', color=\'#463a86\'))')
    content = content.replace('QPushButton("âž• AÃ±adir\\nImÃ¡genes")', 'QPushButton(" AÃ±adir\\nImÃ¡genes")\n        btn_add_img.setIcon(qta.icon(\'mdi.plus\', color=\'#463a86\'))')
    content = content.replace('QPushButton("âž– Quitar\\nSelecciÃ³n")', 'QPushButton(" Quitar\\nSelecciÃ³n")\n        btn_rm_img.setIcon(qta.icon(\'mdi.delete\', color=\'#463a86\'))')
    
    content = content.replace('QPushButton("ðŸ”¼ Subir")', 'QPushButton(" Subir")\n        btn_up.setIcon(qta.icon(\'mdi.chevron-up\', color=\'#463a86\'))')
    content = content.replace('QPushButton("ðŸ”½ Bajar")', 'QPushButton(" Bajar")\n        btn_down.setIcon(qta.icon(\'mdi.chevron-down\', color=\'#463a86\'))')
    content = content.replace('QPushButton("âž– Borrar")', 'QPushButton(" Borrar")\n        btn_remove.setIcon(qta.icon(\'mdi.delete\', color=\'#463a86\'))')
    
    content = content.replace('QPushButton("ðŸ“ Abrir Ruta del Archivo")', 'QPushButton(" Abrir Ruta del Archivo")\n        self.btn_open_result.setIcon(qta.icon(\'mdi.folder-open\', color=\'#FFFFFF\'))')
    content = content.replace('QPushButton("â–¶ï¸ Reproducir")', 'QPushButton(" Reproducir")\n        self.btn_play_result.setIcon(qta.icon(\'mdi.play\', color=\'#FFFFFF\'))')
    
    content = content.replace('QPushButton("Convertir a .TS")', 'QPushButton(" Convertir a .TS")\n        self.btn_convert.setIcon(qta.icon(\'mdi.movie-open-play\', color=\'#FFFFFF\'))')
    content = content.replace('QPushButton("Crear Carrusel .TS")', 'QPushButton(" Crear Carrusel .TS")\n        self.btn_create.setIcon(qta.icon(\'mdi.view-carousel\', color=\'#FFFFFF\'))')
    
    content = content.replace('QPushButton("Cancelar")', 'QPushButton(" Cancelar")\n        self.btn_cancel.setIcon(qta.icon(\'mdi.close\', color=\'#FFFFFF\'))')
    
    # Browse buttons
    content = content.replace('QPushButton("Buscar")\n        btn_browse_out.clicked.connect', 'QPushButton(" Buscar")\n        btn_browse_out.setIcon(qta.icon(\'mdi.folder-search\', color=\'#463a86\'))\n        btn_browse_out.clicked.connect')
    content = content.replace('QPushButton("Buscar")\n        btn_browse_audio.clicked.connect', 'QPushButton(" Buscar")\n        btn_browse_audio.setIcon(qta.icon(\'mdi.folder-search\', color=\'#463a86\'))\n        btn_browse_audio.clicked.connect')
    
    # Labels
    content = content.replace('"â±ï¸ ', '" ')
    
    # Minus/Plus buttons inner labels removal
    content = re.sub(r'minus_layout = QHBoxLayout\(self\.btn_dur_minus\).*?minus_layout\.addWidget\(lbl_minus\)\n', '', content, flags=re.DOTALL)
    content = re.sub(r'plus_layout = QHBoxLayout\(self\.btn_dur_plus\).*?plus_layout\.addWidget\(lbl_plus\)\n', '', content, flags=re.DOTALL)
    
    # Add icons to minus/plus buttons
    content = content.replace('self.btn_dur_minus.setFixedSize(36, 36)', 'self.btn_dur_minus.setIcon(qta.icon(\'mdi.minus\', color=\'#463a86\'))\n        self.btn_dur_minus.setFixedSize(36, 36)')
    content = content.replace('self.btn_dur_plus.setFixedSize(36, 36)', 'self.btn_dur_plus.setIcon(qta.icon(\'mdi.plus\', color=\'#463a86\'))\n        self.btn_dur_plus.setFixedSize(36, 36)')
    
    # Update emojis in list items
    content = content.replace('icon = "ðŸ–¼ï¸" if is_image else "ðŸŽ¬"', 'icon = ""')
    content = content.replace('item.setText(f"{icon}  {os.path.basename(f)}{duration_str}")', 'item.setText(f"{os.path.basename(f)}{duration_str}")\n                item.setIcon(qta.icon("mdi.image" if is_image else "mdi.movie", color="#463a86"))')
    content = content.replace('item.setText(f"ðŸ–¼ï¸  {os.path.basename(f)}")', 'item.setText(f"{os.path.basename(f)}")\n                item.setIcon(qta.icon("mdi.image", color="#463a86"))')
    
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

patch_file("c:/DEV/TSCONVERTER/ui/converter_view.py")
patch_file("c:/DEV/TSCONVERTER/ui/carousel_view.py")

