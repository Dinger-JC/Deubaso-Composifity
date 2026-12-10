# Deubaso Composifity: config
# Developer: Dinger_JC
# Project: https://github.com/Dinger-JC/Deubaso-Composifity
# Telegram channel: https://t.me/Jitus_Circus



# Стандартные библиотеки
import json
import sys
from pathlib import Path

# Сторонние библиотеки
from PySide6.QtCore import *
from PySide6.QtGui import *
from PySide6.QtSvg import *
from PySide6.QtWidgets import *



# Корневая папка проекта
if getattr(sys, 'frozen', False):
    bundle = Path(getattr(sys, '_MEIPASS', Path(sys.executable).resolve().parent))
    project = Path(sys.executable).resolve().parent
    if not (bundle / 'assets' / 'config' / 'sites.json').is_file():
        bundle = project
else:
    bundle = Path(__file__).resolve().parent.parent.parent
    project = bundle

# Индивидуальная папка
(project / 'data').mkdir(parents = True, exist_ok = True)

# Файлы
files = {
    'assets': {
        'config': {
            'colors': bundle / 'assets' / 'config' / 'colors.json',
            'config': bundle / 'assets' / 'config' / 'config.py',
            'sites': bundle / 'assets' / 'config' / 'sites.json'
        },
        'fonts': {
            'font': bundle / 'assets' / 'fonts' / 'universal_antiqua.ttf',
            'font_logs': bundle / 'assets' / 'fonts' / 'jetbrains_mono_nl.ttf'
        },
        'images': {
            'png': {
                'preview': bundle / 'assets' / 'images' / 'png' / 'preview.png'
            },
            'svg': {
                'blocks': {
                    'clock': bundle / 'assets' / 'images' / 'svg' / 'bars' / 'clock.svg',
                    'folder': bundle / 'assets' / 'images' / 'svg' / 'bars' / 'folder.svg'
                },
                'buttons': {
                    'github': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'github.svg',
                    'info': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'info.svg',
                    'logs': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'logs.svg',
                    'settings': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'settings.svg',
                    'stop': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'stop.svg',
                    'telegram': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'telegram.svg',
                    'tiktok': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'tiktok.svg',
                    'trash': bundle / 'assets' / 'images' / 'svg' / 'buttons' / 'trash.svg'
                },
                'other': {
                    'download': bundle / 'assets' / 'images' / 'svg' / 'other' / 'download.svg',
                    'link': bundle / 'assets' / 'images' / 'svg' / 'other' / 'link.svg',
                    'logo': bundle / 'assets' / 'images' / 'svg' / 'other' / 'logo.svg'
                }
            }
        }
    },
    'bin': {
        'ffmpeg': bundle / 'bin' / 'ffmpeg.exe',
        'ffprobe': bundle / 'bin' / 'ffprobe.exe'
    },
    'data': {
        'history': project / 'data' / 'history.json',
        'logs': project / 'data' / 'logs.log',
        'settings': project / 'data' / 'settings.json'
    },
    'modules': {
        'core': project / 'modules' / 'core.py',
        'history': project / 'modules' / 'history.py',
        'info': project / 'modules' / 'info.py',
        'initialization': project / 'modules' / 'initialization.py',
        'logger': project / 'modules' / 'logger.py',
        'logs': project / 'modules' / 'logs.py',
        'main': project / 'modules' / 'main.py',
        'settings': project / 'modules' / 'settings.py'
    }
}

# Сайты
with open(files['assets']['config']['sites'], encoding = 'utf-8') as file:
    sites = json.load(file)

# Цвета
with open(files['assets']['config']['colors'], encoding = 'utf-8') as file:
    colors = json.load(file)

# Настройки
if not files['data']['settings'].is_file():
    settings = {
        'path': str(Path.home() / 'Videos'),
        'history': 1
    }
    with open(files['data']['settings'], 'w', encoding = 'utf-8') as file:
        json.dump(settings, file, indent = 2, ensure_ascii = False)
else:
    with open(files['data']['settings'], encoding = 'utf-8') as file:
        settings = json.load(file)

# История
if not files['data']['history'].is_file():
    with open(files['data']['history'], 'w', encoding = 'utf-8') as file:
        json.dump({}, file, indent = 2, ensure_ascii = False)

# Константы
placeholder = 'Strip2, AnalMedia, Rule34Video, XGroovy, PornoBomba'

# Для ядра
chrome = '131'
tags_quality = ('4k', '2k', '1080p', '720p', '640p', '480p', '360p', '240p', '144p')
factor = {'KiB': 1_024, 'MiB': 1_048_576, 'GiB': 1_073_741_824}
timeout = 30
retries = 5

# Для интерфейса
name = 'Deubaso Composifity'
version = '2026.12.10.4'

size_window = (1000, 600)
size_preview = (534, 300)
size_icon = QSize(30, 30)
size_big = 50
size_small = 30

border_radius_small = 10
border_radius_big = 15

font_small = 14
font_big = 18
font_family = ''

bottom = size_window[1] - 70
margin = 20
length = size_window[0] - margin * 2



def Window(window, title: str, name: str):
    '''Главное окно'''
    window.setWindowTitle(title)
    window.setWindowIcon(QIcon(str(files['assets']['images']['svg']['other']['logo'])))
    window.setFixedSize(size_window[0], size_window[1])
    window.setStyleSheet(f'''
        QMainWindow {{
            background-color: {STYLES.main_gradient}
        }}
    ''')

    text_top = QLabel(name, window)
    text_top.setGeometry(margin, 20, length, 55)
    text_top.setAlignment(Qt.AlignmentFlag.AlignCenter | Qt.AlignmentFlag.AlignVCenter)
    text_top.setStyleSheet(f'''
        QLabel {{
            color: {STYLES.active_gradient}
            font-size: 40px;
        }}
    ''')

    text_version = QLabel(f'Version: {version}', window)
    text_version.setGeometry(5, 5, 200, 20)
    text_version.setStyleSheet(f'''
        background: transparent;
        color: {colors['signal']['info']};
        font-size: {font_small}px;
        font-family: {files['assets']['fonts']['font_logs']};
    ''')



class STYLES:
    empty = '''
        background: transparent;
        border: none;
    '''

    tooltip = f'''
        QToolTip {{
            background-color: {colors['tooltip']['fill']};
            border: 2px solid {colors['tooltip']['stroke']};
            border-radius: 4px;

            color: {colors['signal']['text']};
            font: {files['assets']['fonts']['font_logs']};
            font-size: {font_big}px;
            padding: 2px;
        }}
    '''

    main_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:0, y2:1,
            stop:0 {colors['main']['start']},
            stop:1 {colors['main']['end']}
        );
    '''

    active_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {colors['download']['start']},
            stop:1 {colors['download']['end']}
        );
    '''

    push_gradient = f'''
        qlineargradient(
            spread:pad,
            x1:0, y1:0, x2:1, y2:0,
            stop:0 {colors['download']['start_pressed']},
            stop:1 {colors['download']['end_pressed']}
        );
    '''

    button = f'''
        QPushButton {{
            background-color: {colors['other']['fill']};
            border: 2px solid {colors['other']['stroke']};
            border-radius: {border_radius_small}px;
        }}
    '''

    button_hover = f'''
        QPushButton:hover {{
            background-color: {colors['tooltip']['fill']};
            border-color: {colors['tooltip']['stroke']};
        }}
    '''

    button_pressed = f'''
        QPushButton:pressed {{
            background-color: {colors['other']['press']};
            border-color: {colors['other']['stroke']};
        }}
    '''



class Main_Layouts:
    blocks = {
        'speed': {
            'geometry': [574, 280, 122, 80],
            'title': 'Speed'
        },
        'max_speed': {
            'geometry': [716, 280, 122, 80],
            'title': 'Max speed'
        },
        'size': {
            'geometry': [858, 280, 122, 80],
            'title': 'Size'
        },
        'quality': {
            'geometry': [574, 380, 122, 80],
            'title': 'Quality'
        },
        'fps': {
            'geometry': [716, 380, 122, 80],
            'title': 'FPS'
        },
        'duration': {
            'geometry': [858, 380, 122, 80],
            'title': 'Duration'
        }
    }

    buttons = {
        'download_video': {
            'geometry': [574, bottom, 264, size_big],
            'title': 'Download video',
            'tooltip': 'Download video',
            'icon': None
        },
        'stop': {
            'geometry': [858, bottom, size_big, size_big],
            'title': None,
            'tooltip': 'Abort the download',
            'icon': files['assets']['images']['svg']['buttons']['stop']
        },
        'settings': {
            'geometry': [930, bottom, size_big, size_big],
            'title': None,
            'tooltip': 'Settings',
            'icon': files['assets']['images']['svg']['buttons']['settings']
        }
    }

class Settings_Layouts:
    blocks = {
        'history': {
            'geometry': [margin, 95, length, size_big],
            'tooltip': 'Record link history',
            'icon': files['assets']['images']['svg']['blocks']['clock']
        },
        'folder': {
            'geometry': [margin, 165, length, size_big],
            'tooltip': 'Path for saving downloaded videos',
            'icon': files['assets']['images']['svg']['blocks']['folder']
        }
    }

    buttons = {
        'github': {
            'geometry': [930, bottom, size_big, size_big],
            'tooltip': 'Open GitHub repository',
            'icon': files['assets']['images']['svg']['buttons']['github'],
            'link': 'https://github.com/Dinger-JC/Deubaso-Composifity'
        },
        'telegram': {
            'geometry': [860, bottom, size_big, size_big],
            'tooltip': 'Open Telegram channel',
            'icon': files['assets']['images']['svg']['buttons']['telegram'],
            'link': 'https://t.me/Jitus_Circus'
        },
        'tiktok': {
            'geometry': [790, bottom, size_big, size_big],
            'tooltip': 'Open TikTok account',
            'icon': files['assets']['images']['svg']['buttons']['tiktok'],
            'link': 'https://www.tiktok.com/@dinger_jc'
        },
        'info': {
            'geometry': [margin, bottom, size_big, size_big],
            'tooltip': 'Info',
            'icon': files['assets']['images']['svg']['buttons']['info']
        },
        'logs': {
            'geometry': [margin * 2 + size_big, bottom, size_big, size_big],
            'tooltip': 'Logs',
            'icon': files['assets']['images']['svg']['buttons']['logs']
        },
        'clear_history': {
            'geometry': [margin * 3 + size_big * 2, bottom, size_big, size_big],
            'tooltip': 'Clear history',
            'icon': files['assets']['images']['svg']['buttons']['trash'],
            'command': 'clear'
        }
    }
