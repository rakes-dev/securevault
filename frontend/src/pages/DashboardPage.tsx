import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import api from "../lib/api";

interface Vault { id: number; name: string; created_at: string; }

export default function DashboardPage() {
  const [vaults, setVaults] = useState<Vault[]>([]);
  const [newName, setNewName] = useState("");

  async function load() {
    const res = await api.get("/vaults");
    setVaults(res.data);
  }

  async function createVault() {
    if (!newName.trim()) return;
    await api.post("/vaults", { name: newName });
    setNewName("");
    load();
  }

  useEffect(() => { load(); }, []);

  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-3xl font-bold mb-2">🔐 SecureVault</h1>
      <p className="text-gray-400 mb-8">Your vaults</p>
      <div className="flex gap-2 mb-6">
        <input value={newName} onChange={(e) => setNewName(e.target.value)} placeholder="New vault name"
          className="bg-gray-800 text-white rounded-lg px-4 py-2 border border-gray-700 outline-none focus:border-orange-500" />
        <button onClick={createVault} className="bg-orange-500 hover:bg-orange-600 px-4 py-2 rounded-lg font-semibold transition">
          + Create
        </button>
      </div>
      <div className="grid gap-3">
        {vaults.map((v) => (
          <Link key={v.id} to={`/vaults/${v.id}`}
            className="bg-gray-900 border border-gray-800 hover:border-orange-500/50 rounded-xl p-4 transition flex justify-between items-center">
            <span className="font-medium">{v.name}</span>
            <span className="text-xs text-gray-500">{new Date(v.created_at).toLocaleDateString()}</span>
          </Link>
        ))}
        {vaults.length === 0 && <p className="text-gray-500">No vaults yet. Create one above.</p>}
      </div>
    </div>
  );
}
