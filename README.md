# OpenFrame BIM Workbench for FreeCAD

OpenFrame BIM Workbench - це повнофункціональний робочий стіл (workbench) для FreeCAD, призначений для роботи з будівельними інформаційними моделями (BIM). Він надає інструменти для створення, редагування та управління будівельними елементами з підтримкою стандарту IFC.

## Можливості

### Основні BIM елементи
- **Стіни (Walls)** - створення несучих та не несучих стін
- **Колони (Columns)** - прямокутні та круглі колони
- **Балки (Beams)** - горизонтальні несучі елементи
- **Плити (Slabs)** - перекриття та покрівлі

### IFC підтримка
- **Імпорт IFC** - завантаження IFC файлів з повною геометрією
- **Експорт IFC** - збереження моделей у стандарті IFC 4

### Особливості
- Параметричне моделювання всіх елементів
- Властивості матеріалів
- Метадані IFC для кожного елемента
- Інтеграція з FreeCAD Part Workbench

## Встановлення

### Автоматичне встановлення (через Addon Manager)
1. Відкрийте FreeCAD
2. Перейдіть до **Tools → Addon Manager**
3. Знайдіть "OpenFrame BIM Workbench"
4. Натисніть "Install"
5. Перезапустіть FreeCAD

### Ручне встановлення
1. Завантажте цей репозиторій
2. Скопіюйте папку в директорію Mod FreeCAD:
   - **Linux**: `~/.local/share/FreeCAD/Mod/OpenFrame-BIM-Workbench-for-FreeCAD`
   - **Windows**: `%APPDATA%\FreeCAD\Mod\OpenFrame-BIM-Workbench-for-FreeCAD`
   - **macOS**: `~/Library/Application Support/FreeCAD/Mod/OpenFrame-BIM-Workbench-for-FreeCAD`
3. Перезапустіть FreeCAD

### Залежності
Для роботи з IFC файлами необхідно встановити IfcOpenShell:
```bash
pip install ifcopenshell
```

## Використання

### Створення BIM елементів

#### Створення стіни
1. Перейдіть до OpenFrame BIM Workbench
2. Натисніть на іконку "Wall" на панелі інструментів
3. Налаштуйте параметри в Properties:
   - Length (довжина)
   - Width (товщина)
   - Height (висота)
   - Material (матеріал)

#### Створення колони
1. Натисніть на іконку "Column"
2. Виберіть тип перерізу (Rectangular/Circular)
3. Налаштуйте розміри

#### Створення балки
1. Натисніть на іконку "Beam"
2. Встановіть довжину, ширину та висоту

#### Створення плити
1. Натисніть на іконку "Slab"
2. Налаштуйте розміри та товщину

### Робота з IFC

#### Імпорт IFC файлу
1. Виберіть **OpenFrame BIM → Import IFC**
2. Оберіть IFC файл
3. Дочекайтесь завершення імпорту

#### Експорт в IFC
1. Створіть вашу модель з BIM елементів
2. Виберіть **OpenFrame BIM → Export IFC**
3. Вкажіть ім'я файлу та збережіть

## Структура проекту

```
OpenFrame-BIM-Workbench-for-FreeCAD/
├── Init.py                    # Ініціалізація workbench
├── InitGui.py                 # GUI ініціалізація
├── OpenFrameBIM_Wall.py       # Інструмент для стін
├── OpenFrameBIM_Column.py     # Інструмент для колон
├── OpenFrameBIM_Beam.py       # Інструмент для балок
├── OpenFrameBIM_Slab.py       # Інструмент для плит
├── OpenFrameBIM_IFC.py        # IFC імпорт/експорт
├── Resources/
│   └── icons/                 # SVG іконки
│       ├── OpenFrameBIM.svg
│       ├── Wall.svg
│       ├── Column.svg
│       ├── Beam.svg
│       ├── Slab.svg
│       ├── IFC_Import.svg
│       └── IFC_Export.svg
├── docs/                      # Документація
└── tests/                     # Тести
```

## Властивості елементів

### Загальні властивості
Всі BIM елементи мають наступні властивості:
- **Dimensions** - розміри елемента
- **Material** - матеріал
- **IFC Type** - тип IFC сутності
- **Predefined Type** - підтип за стандартом IFC

### Спеціальні властивості

**Колони:**
- ShapeType - тип перерізу (прямокутний/круглий)

**Балки та Плити:**
- IsStructural - чи є елемент несучим

## Приклади використання

### Приклад 1: Проста будівля
```python
import FreeCAD
import OpenFrameBIM_Wall
import OpenFrameBIM_Column
import OpenFrameBIM_Slab

doc = FreeCAD.newDocument("SimpleBuilding")

# Створення колон
for x in [0, 6000]:
    for y in [0, 6000]:
        col = doc.addObject("Part::FeaturePython", "Column")
        OpenFrameBIM_Column.Column(col)
        OpenFrameBIM_Column.ViewProviderColumn(col.ViewObject)
        col.Placement.Base = FreeCAD.Vector(x, y, 0)

# Створення плити
slab = doc.addObject("Part::FeaturePython", "Slab")
OpenFrameBIM_Slab.Slab(slab)
OpenFrameBIM_Slab.ViewProviderSlab(slab.ViewObject)
slab.Placement.Base = FreeCAD.Vector(0, 0, 3000)

doc.recompute()
```

## Розробка

### Структура класів

Кожен BIM елемент складається з трьох класів:

1. **Object Class** (наприклад, `Wall`) - основний клас об'єкта
   - `__init__` - ініціалізація властивостей
   - `execute` - побудова геометрії
   - `onChanged` - обробка змін властивостей

2. **ViewProvider Class** (наприклад, `ViewProviderWall`) - клас відображення
   - `attach` - прикріплення до сцени
   - `getIcon` - іконка для дерева об'єктів
   - `getDisplayModes` - режими відображення

3. **Command Class** (наприклад, `CommandWall`) - команда створення
   - `GetResources` - метадані команди
   - `Activated` - виконання команди

### Додавання нового елемента

1. Створіть файл `OpenFrameBIM_NewElement.py`
2. Реалізуйте три класи (Object, ViewProvider, Command)
3. Зареєструйте команду: `FreeCADGui.addCommand('OpenFrameBIM_NewElement', CommandNewElement())`
4. Додайте імпорт в `InitGui.py`
5. Додайте команду в toolbar та menu

## Сумісність

- **FreeCAD версія:** 0.20 і вище
- **Python версія:** 3.8+
- **Платформи:** Linux, Windows, macOS
- **IFC версії:** IFC 2x3, IFC 4

## Ліцензія

LGPL-3.0

## Автори

OpenFrame Team

## Підтримка

- **GitHub Issues**: [звіт про помилки](https://github.com/YehorKalinin/OpenFrame-BIM-Workbench-for-FreeCAD/issues)
- **Документація**: [Wiki](https://github.com/YehorKalinin/OpenFrame-BIM-Workbench-for-FreeCAD/wiki)

## Дорожня карта

### Версія 0.2.0
- [ ] Додаткові типи елементів (двері, вікна, сходи)
- [ ] Покращена підтримка IFC властивостей
- [ ] Інструменти для створення складних форм

### Версія 0.3.0
- [ ] Інтеграція з розрахунковими модулями
- [ ] Кошторисні інструменти
- [ ] Візуалізація розкладок арматури

### Версія 1.0.0
- [ ] Повна підтримка IFC 4
- [ ] Collaborative workflows
- [ ] Cloud integration

## Внесок у проект

Ми вітаємо внески від спільноти! Будь ласка, дотримуйтесь наступних кроків:

1. Fork репозиторій
2. Створіть feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit ваші зміни (`git commit -m 'Add some AmazingFeature'`)
4. Push до branch (`git push origin feature/AmazingFeature`)
5. Відкрийте Pull Request