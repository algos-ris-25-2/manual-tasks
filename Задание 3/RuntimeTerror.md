# Задание 3

## Вариант 7

Работу выполняли:
Афанасьев Артемий, Пономарева Софья, Семенов Матвей

$$
A = \begin{pmatrix}
6 & 3 & 0 & \cdots & 0 & 0 \\
3 & 6 & 3 & \cdots & 0 & 0 \\
0 & 3 & 6 & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 6 & 3 \\
0 & 0 & 0 & \cdots & 3 & 6
\end{pmatrix}
$$

Порядок матрицы $n = 6$.

## 1. Вывод рекуррентного соотношения для предложенной матрицы.

$\Delta_n$ - определитель матрицы $A_n$ порядка n.

Определитель матрицы первого порядка
$\Delta_1 = \lvert 6 \rvert = 6$.

Определитель матрицы второго  порядка:

$$
\begin{aligned}
\Delta_2
&= \begin{vmatrix}
a_{11} & a_{12} \\
a_{21} & a_{22}
\end{vmatrix}
= a_{11} \cdot a_{22} - a_{12} \cdot a_{21} \\
&= \begin{vmatrix}
6 & 3 \\
3 & 6
\end{vmatrix}
= 6 \cdot 6 - 3 \cdot 3 = 36 - 9 = 27.
\end{aligned}
$$

Для того чтобы посчитать определитель ленточной матрицы $A_n$, сделаем разложение по первой строке.

$$
\begin{aligned}
\Delta_n
&= \begin{vmatrix}
a_{11} & a_{12} & a_{13} & \cdots & a_{1,n-1} & a_{1n} \\
a_{21} & a_{22} & a_{23} & \cdots & a_{2,n-1} & a_{2n} \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
a_{n-1,1} & a_{n-1,2} & a_{n-1,3} & \cdots & a_{n-1,n-1} & a_{n-1,n} \\
a_{n,1} & a_{n,2} & a_{n,3} & \cdots & a_{n,n-1} & a_{n,n}
\end{vmatrix} \\
&= \sum_{j=1}^{n} (-1)^{1+j} a_{1j} M_{1j},
\end{aligned}
$$

где $M_{ij}$ - определитель матрицы, полученной из $A_n$ вычёркиванием i-й строки и j-го столбца.

Для нашей матрицы это будет:

$$
\begin{aligned}
\Delta_n
&= \begin{vmatrix}
6 & 3 & 0 & \cdots & 0 & 0 \\
3 & 6 & 3 & \cdots & 0 & 0 \\
0 & 3 & 6 & \cdots & 0 & 0 \\
\vdots & \vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & 0 & \cdots & 6 & 3 \\
0 & 0 & 0 & \cdots & 3 & 6
\end{vmatrix} \\
&= (-1)^{1+1} \cdot 6 \cdot M_{11} + (-1)^{1+2} \cdot 3 \cdot M_{12} +
(-1)^{1+3} \cdot 0 \cdot M_{13} \\
&\quad + \cdots + (-1)^{1+n-1} \cdot 0 \cdot M_{1,n-1} +
(-1)^{1+n} \cdot 0 \cdot M_{1,n} \\
&= 6 M_{11} - 3 M_{12},
\end{aligned}
$$

где $M_{11}$ - минор, полученный удалением первой строки и первого столбца :

$$
M_{11} = \begin{vmatrix}
6 & 3 & \cdots & 0 & 0 \\
3 & 6 & \cdots & 0 & 0 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & \cdots & 6 & 3 \\
0 & 0 & \cdots & 3 & 6
\end{vmatrix}
= \Delta_{n-1}.
$$

и $M_{12}$ - минор, полученный удалением первой строки и второго столбца :

$$
M_{12} = \begin{vmatrix}
3 & 3 & \cdots & 0 & 0 \\
0 & 6 & \cdots & 0 & 0 \\
\vdots & \vdots & \ddots & \vdots & \vdots \\
0 & 0 & \cdots & 6 & 3 \\
0 & 0 & \cdots & 3 & 6
\end{vmatrix}.
$$

чтобы вычислить $M_{12}$ разложим определитель по первому столбцу. В первом столбце минора $M_{12}$ ненулевой только элемент 3, стоящий на позиции (1,1) этого минора. После удаления первой строки и столбца в $M_{12}$ у нас остается матрица:

$$
\begin{vmatrix}
6 & \cdots & 0 & 0 \\
\vdots & \vdots & \ddots & \vdots \\
0 & \cdots & 6 & 3 \\
0 & \cdots & 3 & 6
\end{vmatrix}.
$$

Можем заметить, что это изначальная матрица на два порядка ниже, а ее определитель равен $\Delta_{n-2}$. Следовательно, $M_{12} = 3 \cdot \Delta_{n-2}$.

Соединим все, что мы сейчас знаем, и получим рекуррентное соотношение.

$$
\Delta_n = 6 \cdot \Delta_{n-1} - 3 \cdot 3 \cdot \Delta_{n-2}
= 6 \cdot \Delta_{n-1} - 9 \cdot \Delta_{n-2}.
$$

## 2. Составление и решение характеристического уравнения.

У нас есть линейное рекуррентное соотношение глубины 2 с постоянными коэффициентами:

$$
\Delta_n = 6 \cdot \Delta_{n-1} - 9 \cdot \Delta_{n-2}.
$$

Коэффициент перед $\Delta_{n-2}$ не может быть равен нуля, потому что тогда глубина рекуррентного соотношения станет один.

Составим характеристическое уравнение с помощью замены
$\Delta_{n}= \lambda^{n}$.

$$
\lambda^n = 6 \cdot \lambda^{n-1} - 9 \cdot \lambda^{n-2}.
$$

При $n \ge 3$ из $\lambda^{n-2} = 0$ следует $\lambda = 0$. Тогда все члены пробной последовательности $a_k = \lambda^k$ при $k \ge 1$ равны нулю. Мы ищем ненулевые решения вида $\lambda^k$, поэтому берём $\lambda \ne 0$ и можем разделить обе части уравнения на $\lambda^{n-2}$.

$$
\begin{aligned}
\lambda^2 &= 6 \cdot \lambda - 9, \\
\lambda^2 - 6 \cdot \lambda + 9 &= 0.
\end{aligned}
$$

по теореме Виета:

$$
\begin{cases}
\lambda_1 + \lambda_2 = 6, \\
\lambda_1 \cdot \lambda_2 = 9.
\end{cases}
$$

$\lambda_1 = \lambda_2 = 3,$ корень двойной кратности.

## 3. Вывод формулы общего решения.

Для корня $\lambda$ кратности 2 решениями являются $\lambda^n$ и $n\cdot \lambda^n$. Общее решение - их линейная комбинация:

$$
\Delta_n = n \cdot \lambda^n \cdot C_1 + \lambda^n \cdot C_2
= (C_1 \cdot n + C_2) \cdot \lambda^n,
$$

где $C_1$ и $C_2$ - это константы.

Ранее вычислили, что $\lambda= 3,$ поэтому:

$$
\Delta_n = (C_1 \cdot n + C_2) \cdot 3^n.
$$

Константы $C_1,C_2$ находим с помощью посчитанных ранее определителей $\Delta_1 = 6, \Delta_2 = 27$.

$$
\begin{aligned}
&\begin{cases}
\Delta_1 = (C_1 \cdot 1 + C_2) \cdot 3^1, \\
\Delta_2 = (C_1 \cdot 2 + C_2) \cdot 3^2
\end{cases}
\quad \Longleftrightarrow \quad
\begin{cases}
6 = (C_1 + C_2) \cdot 3, \\
27 = (C_1 \cdot 2 + C_2) \cdot 9
\end{cases} \\
\Longleftrightarrow\quad
&\begin{cases}
6 = 3 \cdot C_1 + 3 \cdot C_2, \\
27 = 18 \cdot C_1 + 9 \cdot C_2
\end{cases}
\quad \Longleftrightarrow \quad
\begin{cases}
2 = C_1 + C_2, \\
3 = 2 \cdot C_1 + C_2
\end{cases} \\
\Longleftrightarrow\quad
&\begin{cases}
C_1 = 2 - C_2, \\
3 = 2 \cdot (2 - C_2) + C_2
\end{cases}
\quad \Longleftrightarrow \quad
\begin{cases}
C_1 = 2 - C_2, \\
3 = 4 - 2 \cdot C_2 + C_2
\end{cases} \\
\Longleftrightarrow\quad
&\begin{cases}
C_1 = 2 - C_2, \\
C_2 = 1
\end{cases}
\quad \Longleftrightarrow \quad
\begin{cases}
C_1 = 1, \\
C_2 = 1.
\end{cases}
\end{aligned}
$$

Подставим найденные значение в формулу общего решения:

$$
\Delta_n = (1 \cdot n + 1) \cdot 3^n,
$$

это формула определителя матрицы произвольного порядка.

## 4. Расчет на основе полученной формулы значение определителя матрицы заданного порядка.

По условию порядок матрицы равен 6 ($n = 6$), тогда просто подставляем в формулу 6 вместо n. Получаем:

$$
\Delta_6 = (6 + 1) \cdot 3^6 = 7 \cdot 729 = 5103.
$$

## 5. Проверка полученной формулы.

Чтобы выполнить проверку вычисленной формулы проверим ее на определителе третьего порядка.
Сначала найдем матрицу третьего порядка:

$$
A_3 = \begin{pmatrix}
6 & 3 & 0 \\
3 & 6 & 3 \\
0 & 3 & 6
\end{pmatrix}.
$$

У нас нет наиболее удобной строки, в которой было бы лишь одно число отличное от нуля. Одинаково удобно найти определитель разложением по первой строке или первому столбцу.

Высчитаем определитель разложением по первой строке:

$$
\begin{aligned}
\Delta_3
&= \begin{vmatrix}
6 & 3 & 0 \\
3 & 6 & 3 \\
0 & 3 & 6
\end{vmatrix} \\
&= (-1)^{1+1} \cdot 6 \cdot \begin{vmatrix}
6 & 3 \\
3 & 6
\end{vmatrix} + (-1)^{1+2} \cdot 3 \cdot \begin{vmatrix}
3 & 3 \\
0 & 6
\end{vmatrix} \\
&\quad + (-1)^{1+3} \cdot 0 \cdot \begin{vmatrix}
3 & 6 \\
0 & 3
\end{vmatrix}.
\end{aligned}
$$

$$
\begin{aligned}
\begin{vmatrix}
6 & 3 \\
3 & 6
\end{vmatrix}
&= 6 \cdot 6 - 3 \cdot 3 = 36 - 9 = 27, \\
\begin{vmatrix}
3 & 3 \\
0 & 6
\end{vmatrix}
&= 3 \cdot 6 - 3 \cdot 0 = 18 - 0 = 18.
\end{aligned}
$$

Получаем:

$$
\Delta_3 = \begin{vmatrix}
6 & 3 & 0 \\
3 & 6 & 3 \\
0 & 3 & 6
\end{vmatrix} = 6 \cdot 27 - 3 \cdot 18 = 108.
$$

Теперь посчитаем определитель той же матрицы третьего порядка с помощью общей формулы:

$$
\begin{aligned}
\Delta_n &= (n + 1) \cdot 3^n, \\
\Delta_3 &= (3 + 1) \cdot 3^3 = 4 \cdot 27 = 108.
\end{aligned}
$$

Результат вычисления определителя через разложение по строке совпал с результатом вычисления определителя по формуле.

Можно сделать вывод о том, что формула выведена верно.
