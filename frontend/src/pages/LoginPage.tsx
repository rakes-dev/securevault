import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { useAuthStore } from "../store/authStore";
import api from "../lib/api";

export default function LoginPage() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [masterKey, setMasterKey] = useState("");
  const [error, setError] = useState("");
  const { setTokens, setMasterKey: storeMasterKey } = useAuthStore();
  const navigate = useNavigate();

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    try {
      const res = await api.post("/auth/login", { email, password });
      setTokens(res.data.access_token, res.data.refresh_token);
      storeMasterKey(masterKey); // master key lives in memory only
      navigate("/");
    } catch {
      setError("Invalid credentials or server error.");
    }
  }

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-950">
      <form onSubmit={handleSubmit} className="bg-gray-900 p-8 rounded-xl w-full max-w-sm space-y-4 border border-orange-500/20">
        <h1 className="text-2xl font-bold text-white">🔐 SecureVault</h1>
        <p className="text-gray-400 text-sm">Zero-knowledge secrets manager</p>
        {error && <p className="text-red-400 text-sm">{error}</p>}
        <input type="email" placeholder="Email" value={email} onChange={(e) => setEmail(e.target.value)}
          className="w-full bg-gray-800 text-white rounded-lg px-4 py-2 border border-gray-700 focus:border-orange-500 outline-none" required />
        <input type="password" placeholder="Password" value={password} onChange={(e) => setPassword(e.target.value)}
          className="w-full bg-gray-800 text-white rounded-lg px-4 py-2 border border-gray-700 focus:border-orange-500 outline-none" required />
        <input type="password" placeholder="Master Key (your encryption key)" value={masterKey} onChange={(e) => setMasterKey(e.target.value)}
          className="w-full bg-gray-800 text-white rounded-lg px-4 py-2 border border-gray-700 focus:border-orange-500 outline-none" required />
        <p className="text-xs text-gray-500">Your master key never leaves this browser.</p>
        <button type="submit" className="w-full bg-orange-500 hover:bg-orange-600 text-white font-semibold py-2 rounded-lg transition">
          Unlock Vault
        </button>
      </form>
    </div>
  );
}
