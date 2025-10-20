# AI Logistics Optimizer - Frontend

Interfaz web interactiva construida con React, TypeScript y Vite para visualización y análisis de rutas logísticas.

## 🎨 Características

- 🗺️ **Mapa Interactivo**: Visualización con Leaflet y OpenStreetMap
- 📊 **Panel de Métricas**: KPIs en tiempo real
- 🎯 **Clusters Visuales**: Identificación de zonas estratégicas
- 💡 **Cálculo de ROI**: Estimación de impacto por cluster
- 🔄 **Modo Mock**: Funciona sin backend para demos
- 📱 **Responsive**: Adaptado a móviles y tablets

## 🚀 Instalación

### Requisitos
- Node.js 16 o superior
- npm o yarn

### Pasos

1. **Instalar dependencias:**
```bash
npm install
```

2. **Iniciar servidor de desarrollo:**
```bash
npm run dev
```

La aplicación estará disponible en `http://localhost:5173`

## 🏗️ Estructura

```
frontend/
├── src/
│   ├── components/
│   │   ├── MapView.tsx        # Mapa con Leaflet
│   │   └── StatsPanel.tsx     # Panel de métricas
│   ├── hooks/
│   │   └── useAnalysis.ts     # Hook de análisis
│   ├── services/
│   │   └── api.ts             # Cliente API
│   ├── styles/
│   │   ├── MapView.css
│   │   └── StatsPanel.css
│   ├── mockData.json          # Datos de ejemplo
│   ├── App.tsx                # Componente principal
│   ├── App.css
│   ├── main.tsx               # Entry point
│   └── index.css
├── index.html
├── package.json
├── tsconfig.json
└── vite.config.ts
```

## 🎯 Uso

### Análisis Básico

1. **Abrir la aplicación** en el navegador
2. **Click en "Analizar Rutas"** para procesar las rutas
3. **Visualizar** el mapa con rutas coloreadas:
   - 🔴 Rojo: Rutas con km vacíos
   - 🟢 Verde: Rutas optimizadas
4. **Ver métricas** en el panel lateral

### Cálculo de Impacto

1. **Click en un cluster** (marcador 📍) en el mapa
2. **Ver popup** con información del cluster
3. **Click en "Calcular Impacto"** para ver estimación de ROI
4. **Revisar panel** de impacto estimado

### Modo Mock

Si el backend no está disponible:
1. **Activar "Modo Mock Local"** en el banner superior
2. La aplicación usará datos simulados localmente
3. Ideal para demos sin servidor

## 🔧 Configuración

### Variables de Entorno

Crea un archivo `.env` en la raíz del frontend:

```env
VITE_API_URL=http://localhost:8000
```

### Personalización

#### Cambiar Puerto
Edita `vite.config.ts`:
```typescript
export default defineConfig({
  server: {
    port: 3000  // Cambiar puerto
  }
})
```

#### Cambiar URL del Backend
Edita `src/services/api.ts`:
```typescript
const API_BASE_URL = 'http://tu-backend.com';
```

## 🧪 Testing

### Linting
```bash
npm run lint
```

### Build de Producción
```bash
npm run build
```

### Preview de Build
```bash
npm run preview
```

## 📦 Dependencias Principales

- **React 18.2**: Framework UI
- **TypeScript 5.2**: Tipado estático
- **Vite 5.0**: Build tool y dev server
- **Leaflet 1.9**: Mapas interactivos
- **React-Leaflet 4.2**: Bindings de Leaflet para React
- **Axios 1.6**: Cliente HTTP

## 🎨 Componentes

### MapView
Mapa interactivo con rutas y clusters.

**Props:**
```typescript
interface MapViewProps {
  routes: Route[];
  clusters: Cluster[];
  onClusterClick?: (cluster: Cluster) => void;
}
```

**Características:**
- Auto-zoom a rutas y clusters
- Popups informativos
- Colores diferenciados por estado
- Leyenda integrada

### StatsPanel
Panel de métricas y estadísticas.

**Props:**
```typescript
interface StatsPanelProps {
  metrics: Metrics | null;
  impact: ImpactResult | null;
  loading: boolean;
}
```

**Muestra:**
- Total de kilómetros
- Kilómetros vacíos
- Ratio de vacíos
- Impacto estimado (si hay cluster seleccionado)

## 🎣 Hooks

### useAnalysis
Hook personalizado para gestión de estado del análisis.

**Retorna:**
```typescript
{
  analysis: AnalysisResult | null;
  impact: ImpactResult | null;
  routes: Route[];
  loading: boolean;
  error: string | null;
  useMockData: boolean;
  setUseMockData: (value: boolean) => void;
  performAnalysis: () => Promise<void>;
  calculateClusterImpact: (cluster, radius?) => Promise<void>;
  clearError: () => void;
}
```

## 🌐 API Service

### analyzeRoutes
```typescript
const result = await analyzeRoutes(routes);
```

### calculateImpact
```typescript
const impact = await calculateImpact(cluster, routes, radius);
```

### checkHealth
```typescript
const isHealthy = await checkHealth();
```

## 🎨 Estilos

### Paleta de Colores
- **Primary**: `#667eea` → `#764ba2` (Gradiente)
- **Success**: `#27ae60`
- **Warning**: `#f39c12`
- **Danger**: `#e74c3c`
- **Info**: `#3498db`

### Breakpoints Responsive
- Desktop: `> 1200px`
- Tablet: `968px - 1200px`
- Mobile: `< 968px`

## 🐛 Troubleshooting

### Error: "Cannot connect to server"
1. Verifica que el backend esté corriendo en `http://localhost:8000`
2. Activa "Modo Mock Local" para trabajar sin backend

### Mapa no se muestra
1. Verifica la conexión a internet (usa tiles de OpenStreetMap)
2. Revisa la consola del navegador para errores

### Build falla
```bash
# Limpiar node_modules y reinstalar
rm -rf node_modules package-lock.json
npm install
npm run build
```

## 📱 Responsive Design

La aplicación está optimizada para:
- **Desktop**: Layout de 2 columnas (mapa + panel)
- **Tablet**: Layout ajustado con panel más estrecho
- **Mobile**: Layout de 1 columna (mapa arriba, panel abajo)

## 🚀 Deploy

### Build para Producción
```bash
npm run build
```

Los archivos estarán en `dist/`

### Deploy en Netlify/Vercel
1. Conectar repositorio
2. Build command: `npm run build`
3. Publish directory: `dist`
4. Configurar variable de entorno: `VITE_API_URL`

## 🔐 Seguridad

- No se almacenan credenciales en el código
- CORS configurado en el backend
- Validación de datos en cliente y servidor
- Timeouts en requests HTTP

## ⚡ Performance

### Optimizaciones Implementadas
- Lazy loading de componentes
- Memoización con React hooks
- Debounce en interacciones del mapa
- Build optimizado con Vite

### Métricas
- First Contentful Paint: < 1s
- Time to Interactive: < 2s
- Bundle size: ~200KB (gzipped)

## 🤝 Contribución

Ver [CONTRIBUTING.md](../CONTRIBUTING.md) en la raíz del proyecto.

## 📄 Licencia

MIT License
