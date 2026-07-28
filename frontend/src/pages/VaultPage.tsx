import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import { useAuthStore } from "../store/authStore";
import { importKey, encrypt, decrypt } from "../lib/crypto";
import api from "../lib/api";

interface Secret { id: number; key: string; ciphertext: string; }

export default function VaultPage() {
  const { id } = useParams<{ id: string }>();
  const masterKeyB64 = useAuthStore((s) => s.masterKey);
  const [secrets, setSecrets] = useState<Secret[]>([]);
  const [revealed, setRevealed] = useState<Record<number, string>>({});
  const [newKey, setNewKey] = useState("");
  const [newValue, setNewValue] = useState("");

  async function load() {
    const res = await api.get(`/vaults/${id}/secrets`);
    setSecrets(res.data);
  }

  async function addSecret() {
    if (!newKey.trim() || !newValue.trim() || !masterKeyB64) return;
    const cryptoKey = await importKey(masterKeyB64);
    const ciphertext = await encrypt(newValue, cryptoKey);
    await api.post(`/vaults/${id}/secrets`, { key: newKey, ciphertext });
    setNewKey(""); setNewValue("");
    load();
  }

  async function revealSecret(secret: Secret) {
    if (!masterKeyB64) return;
    const cryptoKey = await importKey(masterKeyB64);
    const plaintext = await decrypt(secret.ciphertext, cryptoKey);
    setRevealed((prev) => ({ ...prev, [secret.id]: plaintext }));
  }

  async function deleteSecret(secretId: number) {
    await api.delete(`/vaults/${id}/secrets/${secretId}`);
    load();
  }

  useEffect(() => { load(); }, [id]);

  return (
    <div className="min-h-screen bg-gray-950 text-white p-8">
      <h1 className="text-2xl font-bold mb-6">Vault #{id}</h1>
      <div className="flex gap-2 mb-8">
        <input value={newKey} onChange={(e) => setNewKey(e.target.value)} placeholder="KEY"
          className="bg-gray-800 text-white rounded-lg px-3 py-2 border border-gray-700 outline-none focus:border-orange-500 font-mono w-40" />
        <input value={newValue} onChange={(e) => setNewValue(e.target.value)} placeholder="value"
          className="bg-gray-800 text-white rounded-lg px-3 py-2 border border-gray-700 outline-none focus:border-orange-500 flex-1" />
        <button onClick={addSecret} className="bg-orange-500 hover:bg-orange-600 px-4 py-2 rounded-lg font-semibold transition">Add</button>
      </div>
      <div className="space-y-2">
        {secrets.map((s) => (
          <div key={s.id} className="bg-gray-900 border border-gray-800 rounded-xl p-4 flex items-center justify-between gap-4">
            <span className="font-mono text-orange-400 w-40 truncate">{s.key}</span>
            <span className="flex-1 font-mono text-sm text-gray-400 truncate">
              {revealed[s.id] ?? "••••••••••••"}
            </span>
            <div className="flex gap-2">
              <button onClick={() => revealSecret(s)} className="text-xs text-gray-400 hover:text-white px-2 py-1 rounded border border-gray-700 hover:border-gray-500 transition">
                {revealed[s.id] ? "Hide" : "Reveal"}
              </button>
              {revealed[s.id] && (
                <button onClick={() => navigator.clipboard.writeText(revealed[s.id]!)}
                  className="text-xs text-gray-400 hover:text-white px-2 py-1 rounded border border-gray-700 hover:border-gray-500 transition">
                  Copy
                </button>
              )}
              <button onClick={() => deleteSecret(s.id)}
                className="text-xs text-red-500 hover:text-red-400 px-2 py-1 rounded border border-red-900 hover:border-red-700 transition">
                Delete
              </button>
            </div>
          </div>
        ))}
        {secrets.length === 0 && <p className="text-gray-500">No secrets yet.</p>}
      </div>
    </div>
  );
}
