import { useEffect, useState } from 'react'
import { inventarioApi } from '../api'
import { Btn, Card, ErrorMsg, Input, PageHeader, StatCard } from '../components/ui'

export default function Inventario() {
  const [items, setItems] = useState([]); const [alerts, setAlerts] = useState({}); const [search, setSearch] = useState(''); const [error, setError] = useState('')
  const load = async () => { try { const [p,a] = await Promise.all([inventarioApi.productos(), inventarioApi.alertas()]); setItems(p); setAlerts(a) } catch(e) { setError(e.message) } }
  useEffect(() => { load() }, [])
  const filtered = items.filter(p => `${p.codigo} ${p.nombre} ${p.categoria}`.toLowerCase().includes(search.toLowerCase()))
  return <div className="flex-1 overflow-y-auto"><PageHeader title="Inventario" subtitle="Productos, stock y alertas por sede" /><div className="p-8 space-y-6"><ErrorMsg msg={error}/><div className="grid grid-cols-1 md:grid-cols-3 gap-4"><StatCard label="Productos" value={items.length} /><StatCard label="Bajo stock" value={alerts.bajo_stock_minimo?.length || 0} tone="amber" /><StatCard label="Próximos a vencer" value={alerts.proximos_a_vencer?.length || 0} tone="red" /></div><Card><div className="p-5 border-b border-slate-100"><Input placeholder="Buscar por código, nombre o categoría" value={search} onChange={e=>setSearch(e.target.value)} /></div><div className="overflow-x-auto"><table className="w-full text-sm"><thead className="bg-slate-50 text-slate-500"><tr><th className="text-left p-4">Código</th><th className="text-left p-4">Producto</th><th className="text-left p-4">Categoría</th><th className="text-right p-4">Venta</th><th className="text-right p-4">Mínimo</th></tr></thead><tbody>{filtered.map(p=><tr key={p.id} className="border-t border-slate-100"><td className="p-4">{p.codigo}</td><td className="p-4 font-medium">{p.nombre}</td><td className="p-4">{p.categoria}</td><td className="p-4 text-right">S/ {p.precio_venta}</td><td className="p-4 text-right">{p.stock_minimo}</td></tr>)}</tbody></table></div></Card></div></div>
}
