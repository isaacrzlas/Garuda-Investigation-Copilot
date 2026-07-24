import { FormEvent, useState } from "react";
import { useMutation, useQuery, useQueryClient } from "@tanstack/react-query";

import { fetchCurrentUser, login, logout } from "../../services/api/authApi";

export function AuthPanel() {
  const [email, setEmail] = useState("admin@garuda.local");
  const [password, setPassword] = useState("garuda");
  const queryClient = useQueryClient();
  const userQuery = useQuery({
    queryKey: ["current-user"],
    queryFn: fetchCurrentUser,
    retry: false
  });
  const loginMutation = useMutation({
    mutationFn: () => login(email, password),
    onSuccess: (response) => {
      queryClient.setQueryData(["current-user"], response.user);
    }
  });

  function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    loginMutation.mutate();
  }

  if (userQuery.data) {
    return (
      <div className="rounded-md border border-stone-300 bg-white p-4 text-sm shadow-panel">
        <p className="font-semibold">{userQuery.data.full_name}</p>
        <p className="mt-1 text-stone-600">{userQuery.data.role}</p>
        <button
          className="focus-ring mt-3 rounded-md border border-stone-300 px-3 py-2 text-xs font-semibold"
          type="button"
          onClick={() => {
            logout();
            queryClient.setQueryData(["current-user"], null);
          }}
        >
          Sign out
        </button>
      </div>
    );
  }

  return (
    <form onSubmit={handleSubmit} className="rounded-md border border-stone-300 bg-white p-4 text-sm shadow-panel">
      <p className="font-semibold">Secure access</p>
      <input className="focus-ring mt-3 w-full rounded-md border border-stone-300 px-3 py-2" value={email} onChange={(event) => setEmail(event.target.value)} aria-label="Email" />
      <input className="focus-ring mt-2 w-full rounded-md border border-stone-300 px-3 py-2" value={password} onChange={(event) => setPassword(event.target.value)} type="password" aria-label="Password" />
      <button className="focus-ring mt-3 rounded-md bg-ink px-3 py-2 text-xs font-semibold text-white" type="submit" disabled={loginMutation.isPending}>
        {loginMutation.isPending ? "Signing in" : "Sign in"}
      </button>
      {loginMutation.isError && <p className="mt-2 text-xs text-red-700">Login failed. Check the email and password.</p>}
    </form>
  );
}
