import numpy as np
import matplotlib.pyplot as plt

# Данные для резонансной частоты (f = f0 = 76 Гц)
f_val = 76       # Гц
I_val = 107      # мА
UR_val = 2.31    # В
UL_val = 15.13   # В
UC_val = 14.5    # В

# Фазовые сдвиги из ЛР №3 (в радианах)
phi_L = np.deg2rad(73)   # UL опережает I на 73°
phi_C = np.deg2rad(-81)  # UC отстает от I на 81°
phi_R = 0                # UR совпадает с I

# Создаем фигуру
fig, ax = plt.subplots(figsize=(10, 10))

# Масштабы (подберем так, чтобы все поместилось)
U_scale = 4.0    # 4 В на отрезок
I_scale = 30     # 30 мА на отрезок

# Длины векторов в масштабе
I_len = (I_val) / I_scale  # I_val уже в мА
UR_len = UR_val / U_scale
UL_len = UL_val / U_scale
UC_len = UC_val / U_scale

# Вычисляем векторы в координатах
# Вектор тока I - по оси X (угол 0)
I_vec = np.array([I_len, 0])

# Вектор UR - совпадает с током
UR_vec = np.array([UR_len, 0])

# Вектор UL - под углом 73° к оси X
UL_vec = np.array([UL_len * np.cos(phi_L), UL_len * np.sin(phi_L)])

# Вектор UC - под углом -81° к оси X
UC_vec = np.array([UC_len * np.cos(phi_C), UC_len * np.sin(phi_C)])

# Вектор U - сумма всех векторов
U_vec = UR_vec + UL_vec + UC_vec
U_len = np.linalg.norm(U_vec)
U_angle = 0 #np.rad2deg(np.arctan2(U_vec[1], U_vec[0]))

print(f"Результирующее напряжение U = {U_len * U_scale:.2f} В")
print(f"Угол φ = {U_angle:.2f}°")

# Рисуем оси со стрелками (увеличим немного оси)
ax.arrow(-1, 0, max(I_len, U_len) + 3, 0, 
         head_width=0.15, head_length=0.3, fc='black', ec='black', linewidth=1)
ax.arrow(0, -2, 0, max(UL_len, abs(UC_len)) + 3, 
         head_width=0.15, head_length=0.3, fc='black', ec='black', linewidth=1)

# Рисуем вектор тока I (черный, толстый)
ax.arrow(0, 0, I_vec[0], I_vec[1], 
         head_width=0.2, head_length=0.35, fc='black', ec='black', linewidth=3)

# Рисуем вектор UL (красный)
ax.arrow(0, 0, UL_vec[0], UL_vec[1], 
         head_width=0.18, head_length=0.3, fc='red', ec='red', linewidth=2.5)

# Рисуем вектор UC (синий)
ax.arrow(0, 0, UC_vec[0], UC_vec[1], 
         head_width=0.18, head_length=0.3, fc='blue', ec='blue', linewidth=2.5)

# Рисуем вектор U (фиолетовый, толстый)
ax.arrow(0, 0, U_len, 0, 
         head_width=0.2, head_length=0.35, fc='purple', ec='purple', linewidth=3.5)

# Рисуем вектор UR (зеленый, очень толстый)
ax.arrow(0, 0, UR_vec[0], UR_vec[1], 
         head_width=0.2, head_length=0.35, fc='green', ec='green', linewidth=4)

# Подписываем вектора (смещаем для видимости)
# I - чуть выше
ax.text(I_vec[0] + 0.2, I_vec[1] + 0.25, 'I', fontsize=16, 
        ha='center', va='center', fontweight='bold', color='black')

# UR - чуть ниже
ax.text(UR_vec[0]/2 + 0.1, UR_vec[1] - 0.3, r'$U_R$', fontsize=16, 
        ha='center', va='center', fontweight='bold', color='green')

# UL - в конце вектора
ax.text(UL_vec[0] + 0.3, UL_vec[1] + 0.45, r'$U_L$', fontsize=16, 
        ha='center', va='center', fontweight='bold', color='red')

# UC - в конце вектора
ax.text(UC_vec[0] - 0.3, UC_vec[1] - 0.4, r'$U_C$', fontsize=16, 
        ha='center', va='center', fontweight='bold', color='blue')

# U - в середине вектора
ax.text(U_vec[0] - 0.5, U_vec[1]/2 + 0.3, r'$U_{ВХ}$', fontsize=16, 
        ha='center', va='center', fontweight='bold', color='purple')



# Рисуем масштабные отрезки (в 4 четверти - под осью Ox)
# Масштаб для тока
scale_x1 = 1
scale_y1 = -1.2
ax.plot([scale_x1, scale_x1 + 1], [scale_y1, scale_y1], 'black', linewidth=3)
ax.text(scale_x1 + 0.5, scale_y1 - 0.15, f'{I_scale} мА', fontsize=11, 
        ha='center', va='top', fontweight='bold')

# Масштаб для напряжения (ниже)
scale_x2 = 1
scale_y2 = -1.7
ax.plot([scale_x2, scale_x2 + 1], [scale_y2, scale_y2], 'black', linewidth=3)
ax.text(scale_x2 + 0.5, scale_y2 - 0.15, f'{U_scale} В', fontsize=11, 
        ha='center', va='top', fontweight='bold')

# Рисуем углы (дуги)
# Угол для UL (73°)
r_angle = min(UL_len, 2.0) * 0.5
theta_UL = np.linspace(0, phi_L, 50)
x_arc_UL = r_angle * np.cos(theta_UL)
y_arc_UL = r_angle * np.sin(theta_UL)
ax.plot(x_arc_UL, y_arc_UL, 'red', linewidth=2)
ax.text(r_angle*np.cos(phi_L/2)*1.3, r_angle*np.sin(phi_L/2)*1.3,
        '73°', fontsize=12, color='red', ha='center', va='center')

# Угол для UC (-81°)
r_angle_uc = min(abs(UC_len), 2.0) * 0.5
theta_UC = np.linspace(0, phi_C, 50)
x_arc_UC = r_angle_uc * np.cos(theta_UC)
y_arc_UC = r_angle_uc * np.sin(theta_UC)
ax.plot(x_arc_UC, y_arc_UC, 'blue', linewidth=2)
ax.text(r_angle_uc*np.cos(phi_C/2)*1.3, r_angle_uc*np.sin(phi_C/2)*1.3,
        '-81°', fontsize=12, color='blue', ha='center', va='center')

# Угол φ (между U и I)
if abs(U_angle) > 1:
    r_phi = min(U_len, 2.0) * 0.4
    theta_phi = np.linspace(0, np.deg2rad(U_angle), 50)
    x_arc_phi = r_phi * np.cos(theta_phi)
    y_arc_phi = r_phi * np.sin(theta_phi)
    ax.plot(x_arc_phi, y_arc_phi, 'orange', linewidth=2.5)
    ax.text(r_phi*np.cos(np.deg2rad(U_angle/2))*1.4, 
            r_phi*np.sin(np.deg2rad(U_angle/2))*1.4,
            f'φ={U_angle:.1f}°', fontsize=13, color='darkorange',
            ha='center', va='center', fontweight='bold',
            bbox=dict(boxstyle='round,pad=0.3', facecolor='white', alpha=0.9))

# Подписываем оси
ax.text(max(I_len, U_len) + 2, -0.4, '+1', fontsize=14, 
        ha='center', va='center', fontweight='bold')
ax.text(0.2, max(UL_len+0.4, abs(UC_len)) + 1, '+j', fontsize=14, 
        ha='center', va='center', fontweight='bold')

# Добавляем информационную панель
info_text = f'f = {f_val} Гц (резонанс)\n'
info_text += f'I = {I_val} мА\n'
info_text += f'$U_R$ = {UR_val} В\n'
info_text += f'$U_L$ = {UL_val} В\n'
info_text += f'$U_C$ = {UC_val} В\n'
info_text += f'$U_{{ВХ}}$ = {U_len * U_scale:.2f} В\n'
info_text += f'φ = {U_angle:.2f}°'

ax.text(0.60, 0.98, info_text,
        transform=ax.transAxes, fontsize=11,
        verticalalignment='top', horizontalalignment='left',
        bbox=dict(boxstyle='round', facecolor='lightyellow', 
                 alpha=0.95, edgecolor='gold', linewidth=1.5))

# Настройка графика
max_x = max(I_len, UR_len, UL_len, abs(UC_len), abs(U_vec[0])) + 2
max_y = max(abs(UL_vec[1]), abs(UC_vec[1]), abs(U_vec[1])) + 2

ax.set_xlim(-1, max_x+1)
ax.set_ylim(-max_y, max_y)
ax.set_aspect('equal')
ax.grid(False)
ax.set_xticks([])
ax.set_yticks([])

# Заголовок
plt.title('Векторная диаграмма при резонансе', fontsize=16, pad=20, fontweight='bold')

plt.tight_layout()
plt.show()

# Вывод информации в консоль
print("\n" + "="*60)
print("ПАРАМЕТРЫ ВЕКТОРОВ:")
print("="*60)
print(f"Длина I: {I_len:.2f} усл.ед. ({I_val} мА)")
print(f"Длина UR: {UR_len:.2f} усл.ед. ({UR_val} В)")
print(f"Длина UL: {UL_len:.2f} усл.ед. ({UL_val} В)")
print(f"Длина UC: {UC_len:.2f} усл.ед. ({UC_val} В)")
print(f"Длина U: {U_len:.2f} усл.ед. ({U_len * U_scale:.2f} В)")
print(f"Угол U: {U_angle:.2f}°")
