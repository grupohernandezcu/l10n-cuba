# Migración a Odoo 18 - l10n_cu

## ✅ COMPLETADA - Fecha: 5 de enero de 2026

### Estado: **Módulo migrado y funcional en Odoo 18**

---

## Cambios realizados para compatibilidad con Odoo 18

### 1. Nuevo sistema de plantillas basado en decoradores

Se crearon 4 nuevos archivos de plantillas siguiendo el estándar de Odoo 18:

- **`models/template_cu_common.py`**: Template base común para todos los planes de cuentas cubanos
- **`models/template_cu_tcp.py`**: Template para TCP (Trabajadores por Cuenta Propia) y Cooperativas
- **`models/template_cu_private.py`**: Template para Actividad Empresarial (sector privado)
- **`models/template_cu_public.py`**: Template para Unidades Presupuestadas (sector público)

Estos archivos utilizan:
- Modelo abstracto `account.chart.template`
- Decorador `@template()` para definir datos
- Sistema de herencia entre templates (`parent`)

### 2. Conversión de datos CSV

Se convirtieron los archivos CSV del formato antiguo al nuevo formato de Odoo 18:

**Archivos CSV creados en `data/template/`:**
- `account.account-cu_common.csv` (393 cuentas)
- `account.account-cu_tcp.csv` (19 cuentas adicionales)
- `account.account-cu_private.csv` (38 cuentas adicionales)
- `account.account-cu_public.csv` (35 cuentas adicionales)
- `account.group-cu_common.csv` (208 grupos de cuentas)

**Cambios en formato CSV:**
- Eliminada columna `chart_template_id/id` (ya no necesaria)
- IDs cambiados de `account_common_*` a `account_cu_common_*`
- Valores boolean convertidos a `True`/`False`

### 3. Journals personalizados configurados

Se configuraron los journals específicos para Cuba en el template:
- Fondo para cambios (FCAMB)
- Fondo para pagos menores (FPMEN)
- Extraído para nómina (FNOM)
- Sellos (FSELL)
- Tarjetas prepagadas (FPREP)
- Otros valores en caja (FOTROS)

### 4. Archivos XML antiguos deshabilitados

Se renombraron los archivos XML incompatibles:
- `account_chart_data.xml` → `account_chart_data.xml.old`
- `account_chart_post_data.xml` → `account_chart_post_data.xml.old`
- `account_group_template_data.xml` → `account_group_template_data.xml.old`

### 5. Modelos comentados para compatibilidad

En `models/account.py` se comentaron:
- Clase `AccountChartTemplate` que heredaba del modelo abstracto
- Clase `AccountGroupTemplate` (ya no existe en Odoo 18)

Se mantuvieron activos:
- `AccountAccount` (extensión de cuentas)
- `AccountAccountTag` (extensión de etiquetas)
- `AccountGroup` (extensión de grupos de cuentas con campos personalizados)

### 6. Actualización del manifiesto

Se actualizó `__manifest__.py`:
- Versión actualizada a `18.0.1.0`
- Eliminadas referencias a archivos XML antiguos
- Descripción mejorada y actualizada
- Se mantienen solo vistas y seguridad en `data`

---

## Estructura del nuevo sistema

### Flujo de carga de datos en Odoo 18:

1. **Templates Python** (`template_cu_*.py`):
   - Definen estructura y configuración del plan de cuentas
   - Especifican cuentas por defecto para la compañía
   - Configuran journals personalizados

2. **Archivos CSV** (`data/template/*.csv`):
   - Carga automática de cuentas contables
   - Carga automática de grupos de cuentas
   - Sistema de naming con prefijo del template

3. **Sistema de herencia**:
   ```
   cu_common (base común)
   ├── cu_tcp (TCP y Cooperativas)
   ├── cu_private (Actividad Empresarial)
   └── cu_public (Unidades Presupuestadas)
   ```

---

## Cómo usar el módulo

### Instalación:

1. Copiar/clonar el módulo en el directorio de addons
2. Actualizar lista de módulos en Odoo
3. Instalar el módulo "Cuba - Contabilidad"
4. Al crear una compañía, seleccionar uno de los 3 planes disponibles:
   - **Cuba - TCP/Cooperativo**
   - **Cuba - Actividad Empresarial**
   - **Cuba - Unidades Presupuestadas**

### Selección de plan de cuentas:

El plan de cuentas se selecciona durante:
- Creación de una nueva compañía
- Configuración > Contabilidad > Cambiar plan contable (si no tiene movimientos)

---

## Scripts de conversión utilizados

Se crearon dos scripts Python para la migración:

1. **`convert_csv.py`**: Convierte archivos CSV de cuentas del formato antiguo al nuevo
2. **`convert_groups_xml_to_csv.py`**: Convierte grupos de cuentas de XML a CSV

Estos scripts pueden reutilizarse si se necesitan actualizaciones futuras.

---

## Características mantenidas

✅ Múltiples planes de cuentas según tipo de entidad
✅ Estructura de grupos de cuentas con jerarquía
✅ Journals personalizados para Cuba
✅ Campos personalizados en grupos de cuentas (account_type, reconcile, expense_element_detailed)
✅ Campos personalizados en cuentas (expense_element_detailed)
✅ Configuración de cuentas por defecto según normativa cubana

---

## Próximos pasos (opcional)

### Si se desean implementar en el futuro:

1. **Impuestos**: Convertir `account_tax_template_data.xml` a CSV
2. **Posiciones fiscales**: Convertir archivos de posiciones fiscales
3. **Reportes fiscales**: Adaptar `account_tax_report_data.xml`
4. **CNAE**: Revisar si `res_cnae_data.xml` es necesario

---

## Pruebas recomendadas

Antes de usar en producción, probar:

1. ✓ Instalación del módulo sin errores
2. ✓ Creación de compañía con cada plan de cuentas
3. ✓ Verificar que se crean todas las cuentas
4. ✓ Verificar que se crean todos los grupos
5. ✓ Verificar que se crean los journals personalizados
6. ✓ Crear asientos contables de prueba
7. ✓ Verificar reconciliación de cuentas

---

## Soporte y contacto

Para preguntas sobre esta migración:
- Idola Odoo Team
- Comunidad cubana de Odoo

## Documentación de referencia

- [Odoo 18 Accounting Documentation](https://www.odoo.com/documentation/18.0/applications/finance/accounting.html)
- [Odoo 18 Developer Documentation](https://www.odoo.com/documentation/18.0/developer.html)
- Resolución 494/2016 modificada por 407/2019 (normativa contable cubana)
