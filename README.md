# Acciones de GitHub: Automatizando el Multiverso de los Vengadores

## Introducción

En esta práctica he creado un pequeño programa en Python que gestiona los héroes de varios universos y le he añadido STARK-CI, un sistema automático con GitHub Actions que comprueba el código cada vez que hago un push a `main` o abro una Pull Request.

He trabajado desde Windows 11, conectada por SSH a mi Ubuntu Server con el usuario `bea`. El repositorio es https://github.com/Beatrizalonso05/stark-multiverso-actions

## Índice

1. Preparación del entorno  
   1.1. Git y Python  
   1.2. Clave SSH para GitHub  

2. Fase 1. Repositorio del multiverso  
   2.1. Repositorio en GitHub  
   2.2. Proyecto local  
   2.3. Programa multiverso.py  
   2.4. Publicación del código  

3. Fase 2. Pruebas automáticas  
   3.1. Archivo de pruebas  
   3.2. Ejecución de las pruebas  

4. Fase 3. Primer workflow  
   4.1. Archivo stark-ci.yml  
   4.2. Primera ejecución  
   4.3. Ejecución manual  

5. Fase 4. Provocar y solucionar un fallo  
   5.1. Rama con error  
   5.2. Pull Request fallida  
   5.3. Corrección y fusión  

6. Fase 5. Varios jobs y artefactos  
   6.1. Generador de informes  
   6.2. Workflow con tres jobs  
   6.3. Descarga del artefacto  

7. Fase 6. Universo alternativo de Spider-Man  

8. Fase 7. Protección de la rama main  

9. Fase 8. Trabajo colaborativo  
   9.1. Ramas y Pull Requests  
   9.2. Error de Doctor Strange  
   9.3. Revisión  
   9.4. Corrección de Doctor Strange  
   9.5. Conflictos de fusión  
   9.6. Resultado final  

10. Fase 9. Reto individual  
    10.1. Función eliminar_heroe  
    10.2. Pruebas y resultado  

11. Problemas encontrados  

12. Conclusiones  

## Estructura del proyecto

```text
GitHubActions_BeatrizAlonso/
├── README.md
├── .gitignore
├── multiverso.py
├── generar_informe.py
├── .github/
│   └── workflows/
│       └── stark-ci.yml
├── heroes/
│   └── __init__.py
├── tests/
│   ├── __init__.py
│   └── test_multiverso.py
└── capturas/
    ├── 01-entorno.png
    ├── 02-acceso-github.png
    ├── 03-crear-repo.png
    ├── 04-estructura.png
    ├── 05-ejecutar-programa.png
    ├── 06-push-inicial.png
    ├── 07-repo-github.png
    ├── 08-pruebas-locales.png
    ├── 09-push-workflow.png
    ├── 10-ejecucion-correcta.png
    ├── 11-ejecucion-manual.png
    ├── 12-fallo-local.png
    ├── 13-pr-fallida.png
    ├── 14-ejecucion-fallida.png
    ├── 15-correccion-local.png
    ├── 16-pr-correcta.png
    ├── 17-pr-fusionada.png
    ├── 18-informe-local.png
    ├── 19-push-tres-jobs.png
    ├── 20-tres-jobs.png
    ├── 21-artefacto-descargado.png
    ├── 22-spiderman-local.png
    ├── 23-pr-spiderman.png
    ├── 24-log-main.png
    ├── 25-proteccion-main.png
    ├── 26-push-bloqueado.png
    ├── 27-strange-fallo-local.png
    ├── 28-tres-prs.png
    ├── 29-pr-strange-fallida.png
    ├── 30-comentario-revision.png
    ├── 31-pr-strange-corregida.png
    ├── 32-pr-conflicto.png
    ├── 33-conflicto-local.png
    ├── 34-conflicto-resuelto.png
    ├── 35-conflicto-strange-resuelto.png
    ├── 36-main-final.png
    ├── 37-reto-local.png
    └── 38-pr-reto.png
```

## Desarrollo

### 1. Preparación del entorno

#### 1.1. Git y Python

Me he conectado al servidor por SSH desde el CMD y he configurado Git con mi usuario de GitHub. Tengo Git 2.43.0 y Python 3.12.3, así que cumplo el requisito de Python 3.11 o superior. En Ubuntu he usado `python3` en vez de `python`.

```bash
ssh bea@IP_DEL_SERVIDOR
git config --global user.name "Beatrizalonso05"
git config --global user.email "alonsopaulino.beatriz@gmail.com"
git config --global init.defaultBranch main
git --version
python3 --version
```

**Captura 01. Configuración de Git y versiones**

![Captura 01](capturas/01-entorno.png)

#### 1.2. Clave SSH para GitHub

Al principio GitHub me daba `Permission denied (publickey)`, así que he creado una clave SSH y la he añadido en Settings, SSH and GPG keys. Por eso he usado la dirección SSH del repositorio en vez de la HTTPS del enunciado.

```bash
ssh-keygen -t ed25519 -C "alonsopaulino.beatriz@gmail.com"
cat ~/.ssh/id_ed25519.pub
ssh -T git@github.com
```

**Captura 02. Acceso a GitHub con la clave SSH**

![Captura 02](capturas/02-acceso-github.png)

### 2. Fase 1. Repositorio del multiverso

#### 2.1. Repositorio en GitHub

He creado el repositorio vacío para que todo el proyecto saliera de mi servidor.

| Campo | Valor |
| --- | --- |
| Repository name | stark-multiverso-actions |
| Description | Sistema de control automatizado del multiverso |
| Visibility | Public |
| Add README | Desactivado |
| Add .gitignore | Desactivado |

**Captura 03. Creación del repositorio**

![Captura 03](capturas/03-crear-repo.png)

#### 2.2. Proyecto local

He creado la carpeta del proyecto, he iniciado Git y he hecho la estructura de carpetas. El archivo `stark-ci.yml` lo he creado más tarde, en la fase 3, porque si se sube vacío GitHub da error.

```bash
mkdir stark-multiverso-actions
cd stark-multiverso-actions
git init
git branch -M main
mkdir -p .github/workflows heroes tests
touch heroes/__init__.py tests/__init__.py
```

**Captura 04. Estructura inicial**

![Captura 04](capturas/04-estructura.png)

#### 2.3. Programa multiverso.py

He creado `multiverso.py` con el diccionario de universos y las funciones `obtener_heroes`, `contar_heroes`, `agregar_heroe` y `existe_heroe`. También he creado el `.gitignore` y el README inicial del enunciado.

```bash
python3 multiverso.py
```

**Captura 05. Ejecución del programa**

![Captura 05](capturas/05-ejecutar-programa.png)

#### 2.4. Publicación del código

```bash
git add .
git commit -m "Inicio del proyecto STARK Multiverso"
git remote add origin git@github.com:Beatrizalonso05/stark-multiverso-actions.git
git push -u origin main
```

En GitHub ya aparecían los archivos y las carpetas `heroes` y `tests`. La carpeta `.github` todavía no salía porque estaba vacía.

**Captura 06. Primer push**

![Captura 06](capturas/06-push-inicial.png)

**Captura 07. Repositorio en GitHub**

![Captura 07](capturas/07-repo-github.png)

### 3. Fase 2. Pruebas automáticas

#### 3.1. Archivo de pruebas

He creado `tests/test_multiverso.py` con cinco pruebas. El método `setUp()` restaura el diccionario antes de cada prueba para que unas no afecten a otras.

#### 3.2. Ejecución de las pruebas

```bash
python3 -m unittest discover -s tests -v
```

Han pasado las 5 pruebas. Aquí he entendido que ejecutar el programa no es lo mismo que comprobar que funciona bien.

**Captura 08. Pruebas en local**

![Captura 08](capturas/08-pruebas-locales.png)

### 4. Fase 3. Primer workflow

#### 4.1. Archivo stark-ci.yml

Un workflow es un archivo YAML dentro de `.github/workflows/` que indica a GitHub qué tareas tiene que hacer y cuándo. El mío tiene un job que descarga el código, instala Python 3.12 y ejecuta las pruebas. Se activa con estos eventos:

- **push:** al subir código a `main`.
- **pull_request:** al abrir o actualizar una Pull Request hacia `main`.
- **workflow_dispatch:** al lanzarlo a mano desde Actions.

```bash
git add .
git commit -m "Creado sistema automatico STARK-CI"
git push
```

**Captura 09. Subida de las pruebas y del workflow**

![Captura 09](capturas/09-push-workflow.png)

#### 4.2. Primera ejecución

En la pestaña Actions ha aparecido la ejecución y todos los pasos han salido en verde.

**Captura 10. Ejecución correcta**

![Captura 10](capturas/10-ejecucion-correcta.png)

**¿En qué ordenador se han ejecutado las pruebas?**

En una máquina virtual Ubuntu de GitHub (`ubuntu-latest`), no en mi servidor.

**¿Hemos necesitado tener nuestro ordenador encendido después del push?**

No, todo se ejecuta en GitHub.

**¿Qué sucedería si Python no estuviera correctamente instalado?**

Fallaría ese paso, no se harían los siguientes y la ejecución saldría en rojo.

**¿Qué diferencia existe entre run y uses?**

`uses` utiliza una acción ya hecha, como `actions/setup-python`, y `run` ejecuta comandos de terminal.

#### 4.3. Ejecución manual

He lanzado el workflow con Run workflow sobre `main`, así que el mismo workflow se puede activar con distintos eventos.

**Captura 11. Ejecución por push y manual**

![Captura 11](capturas/11-ejecucion-manual.png)

### 5. Fase 4. Provocar y solucionar un fallo

#### 5.1. Rama con error

He creado la rama `feature/ultron` y he cambiado `contar_heroes` para que sume un héroe de más.

```bash
git switch -c feature/ultron
```

```python
return len(obtener_heroes(universo)) + 1
```

En local han fallado dos pruebas con `AssertionError: 4 != 3`.

**Captura 12. Fallo en local**

![Captura 12](capturas/12-fallo-local.png)

#### 5.2. Pull Request fallida

He subido la rama y he abierto la Pull Request `Ultron intenta modificar el contador de héroes`. El push a la rama no lanzó el workflow, porque solo se activa con push a `main`; lo lanzó la Pull Request.

**Captura 13. Pull Request con la comprobación fallida**

![Captura 13](capturas/13-pr-fallida.png)

**Captura 14. Registro del fallo**

![Captura 14](capturas/14-ejecucion-fallida.png)

**¿Por qué GitHub ha considerado incorrecta la modificación?**

Porque las pruebas no han obtenido el resultado esperado y el paso ha terminado con error.

**¿Qué prueba ha detectado el problema?**

`test_contar_heroes` y `test_evitar_duplicados`, que esperaban 3 héroes y han recibido 4.

**¿Qué significa el código de salida 1?**

Que el comando ha terminado con error. El 0 significa que ha ido bien.

#### 5.3. Corrección y fusión

He quitado el `+ 1`, he comprobado las pruebas y he subido la corrección. La Pull Request se ha vuelto a ejecutar y ha salido en verde, así que la he fusionado.

```bash
git add .
git commit -m "Corregido error introducido por Ultron"
git push
```

**Captura 15. Corrección en local**

![Captura 15](capturas/15-correccion-local.png)

**Captura 16. Pull Request corregida**

![Captura 16](capturas/16-pr-correcta.png)

**Captura 17. Pull Request fusionada**

![Captura 17](capturas/17-pr-fusionada.png)

### 6. Fase 5. Varios jobs y artefactos

#### 6.1. Generador de informes

He creado `generar_informe.py`, que crea `informe_multiverso.txt` con los universos y el total de héroes. He añadido el informe al `.gitignore` para no subirlo.

```bash
python3 generar_informe.py
echo "informe_multiverso.txt" >> .gitignore
```

**Captura 18. Informe en local**

![Captura 18](capturas/18-informe-local.png)

#### 6.2. Workflow con tres jobs

He cambiado el workflow por la versión con tres jobs:

| Job | Qué hace |
| --- | --- |
| Validar sintaxis Python | Comprueba la sintaxis con `py_compile` |
| Ejecutar pruebas unitarias | Ejecuta las pruebas |
| Generar informe del multiverso | Espera a los otros dos con `needs` y guarda el informe como artefacto |

**Captura 19. Subida del workflow de tres jobs**

![Captura 19](capturas/19-push-tres-jobs.png)

**Captura 20. Los tres jobs y el artefacto**

![Captura 20](capturas/20-tres-jobs.png)

#### 6.3. Descarga del artefacto

He descargado `informe-stark-multiverso` desde Artifacts y he abierto el informe. La hora es distinta de la de mi informe local, así que lo ha generado GitHub.

**Captura 21. Informe descargado**

![Captura 21](capturas/21-artefacto-descargado.png)

**¿Por qué los dos primeros jobs pueden ejecutarse al mismo tiempo?**

Porque no dependen el uno del otro.

**¿Qué ocurre si ejecutar-pruebas falla? ¿Se genera el informe?**

El job del informe se salta y no se genera. Lo he visto en la fase 8 (captura 29).

**¿Qué función tiene needs?**

Hace que un job espere a que otros terminen bien.

**¿El archivo de informe se ha subido al repositorio mediante un commit?**

No, está en el `.gitignore`. Solo se guarda como artefacto.

### 7. Fase 6. Universo alternativo de Spider-Man

En la rama `feature/universo-spiderman` he añadido `Tierra-120703` al diccionario, a `setUp()` y una prueba nueva. Si no lo añado en `setUp()`, la prueba falla porque el diccionario se restaura antes de cada prueba.

```bash
git switch -c feature/universo-spiderman
git push -u origin feature/universo-spiderman
```

**Captura 22. Universo Spider-Man en local**

![Captura 22](capturas/22-spiderman-local.png)

**Captura 23. Pull Request de Spider-Man**

![Captura 23](capturas/23-pr-spiderman.png)

**Captura 24. Historial de main**

![Captura 24](capturas/24-log-main.png)

### 8. Fase 7. Protección de la rama main

En Settings, Branches he creado una regla para `main` que obliga a usar Pull Requests y a que pasen Validar sintaxis Python y Ejecutar pruebas unitarias. No he puesto aprobaciones obligatorias porque trabajaba sola.

**Captura 25. Regla de protección**

![Captura 25](capturas/25-proteccion-main.png)

Para comprobarlo he intentado hacer un push directo a `main` y GitHub lo ha rechazado. Luego he deshecho el commit de prueba.

```bash
git commit --allow-empty -m "Prueba de proteccion de main"
git push
git reset --hard origin/main
```

**Captura 26. Push a main bloqueado**

![Captura 26](capturas/26-push-bloqueado.png)

### 9. Fase 8. Trabajo colaborativo

#### 9.1. Ramas y Pull Requests

Esta fase la he hecho sola, haciendo yo los papeles de los alumnos A, B y C en mi repositorio. La misión opcional del alumno D no la he hecho.

| Papel | Rama | Misión |
| --- | --- | --- |
| Alumno A | `feature/thor` | Tierra-Asgard con 3 héroes |
| Alumno B | `feature/spiderman` | Tierra-Arácnida con 2 héroes |
| Alumno C | `feature/strange` | Tierra-Mística con 3 héroes |

En la rama de Strange he puesto un error a propósito: solo 2 héroes cuando la prueba espera 3.

**Captura 27. Error de Strange en local**

![Captura 27](capturas/27-strange-fallo-local.png)

**Captura 28. Las tres Pull Requests**

![Captura 28](capturas/28-tres-prs.png)

#### 9.2. Error de Doctor Strange

La Pull Request de Strange ha fallado con `AssertionError: 2 != 3`. El job del informe se ha saltado por el `needs`.

**Captura 29. Fallo de Strange en GitHub**

![Captura 29](capturas/29-pr-strange-fallida.png)

#### 9.3. Revisión

He dejado un comentario de revisión en la Pull Request de Thor. Lo he escrito yo porque no tenía compañeros.

**Captura 30. Comentario de revisión**

![Captura 30](capturas/30-comentario-revision.png)

#### 9.4. Corrección de Doctor Strange

He añadido a Bruja Escarlata como tercer héroe y la Pull Request ha pasado a verde. Así he completado el ciclo: commit con error, Pull Request, detección, corrección, nueva ejecución y fusión.

**Captura 31. Strange corregido**

![Captura 31](capturas/31-pr-strange-corregida.png)

#### 9.5. Conflictos de fusión

Al fusionar Thor, las Pull Requests de Spider-Man y Strange han tenido conflictos, porque las tres ramas cambiaban la misma parte del diccionario. Los he resuelto en la terminal trayendo `main` a cada rama y quedándome con los dos universos.

```bash
git switch feature/spiderman
git merge main
python3 ~/resolver.py
python3 -m unittest discover -s tests
git add .
git commit -m "Resuelto conflicto con main en feature/spiderman"
git push
```

`resolver.py` es un pequeño script que tenía fuera del repositorio y que quita las marcas del conflicto, igual que se haría a mano con `nano`.

**Captura 32. Pull Request con conflicto**

![Captura 32](capturas/32-pr-conflicto.png)

**Captura 33. Conflicto en local**

![Captura 33](capturas/33-conflicto-local.png)

**Captura 34. Conflicto de Spider-Man resuelto**

![Captura 34](capturas/34-conflicto-resuelto.png)

**Captura 35. Conflicto de Strange resuelto**

![Captura 35](capturas/35-conflicto-strange-resuelto.png)

#### 9.6. Resultado final

Al final, `main` tiene los tres universos nuevos y pasan las 9 pruebas.

**Captura 36. Historial final de main**

![Captura 36](capturas/36-main-final.png)

### 10. Fase 9. Reto individual

#### 10.1. Función eliminar_heroe

He elegido la Misión Capitán América, en la rama `feature/capitan-america`.

```python
def eliminar_heroe(universo, heroe):
    """Retira un héroe de un universo. Devuelve True si lo elimina y False si no existe."""
    if heroe in obtener_heroes(universo):
        universos[universo].remove(heroe)
        return True
    return False
```

#### 10.2. Pruebas y resultado

| Prueba | Tipo |
| --- | --- |
| Eliminar a Thor de Tierra-616 | Normal |
| Eliminar el último héroe de un universo | Caso límite |
| Eliminar un héroe que no existe | Incorrecta |
| Eliminar en un universo que no existe | Incorrecta |

Han pasado las 13 pruebas del proyecto en local y en GitHub Actions, y he fusionado la Pull Request.

**Captura 37. Reto en local**

![Captura 37](capturas/37-reto-local.png)

**Captura 38. Pull Request del reto**

![Captura 38](capturas/38-pr-reto.png)

### 11. Problemas encontrados

- **La IP del servidor cambiaba:** la miraba cada día con `hostname -I` y usaba la de `enp0s3`.
- **Aviso de huella SSH cambiada:** esa IP estaba guardada con otra máquina. He comprobado la huella en el servidor y he borrado la antigua con `ssh-keygen -R`.
- **Me desconecté del SSH a mitad de un paso:** he vuelto a entrar y he comprobado con `git status` y `git log` qué faltaba.
- **El botón Merge seguía activo con la PR en rojo:** lo he solucionado con la protección de la fase 7.
- **Aviso de Node.js 20 en upload-artifact:** solo es un aviso, la ejecución ha terminado bien.

## 12. Conclusiones

Con esta práctica he entendido que GitHub Actions comprueba el código de forma automática y que, junto a la protección de ramas, impide que llegue a `main` algo que no pasa las pruebas. Lo que más me ha costado han sido los conflictos de fusión y algunos problemas con la conexión SSH. La parte colaborativa la he hecho sola, así que no he podido trabajar en equipo de verdad.
