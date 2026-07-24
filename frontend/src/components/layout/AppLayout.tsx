import { NavLink, Outlet } from "react-router-dom";
import { useQuery } from "@tanstack/react-query";
import { AuthPanel } from "./AuthPanel";
import { fetchCurrentUser } from "../../services/api/authApi";
import { StatusMessage } from "../ui/StatusMessage";

const navItems = [
  { label: "Dashboard", to: "/" },
  { label: "AI Copilot", to: "/copilot" },
  { label: "Investigation Search", to: "/cases" },
  { label: "Analytics", to: "/analytics" },
  { label: "Crime Network", to: "/network" },
  { label: "Reports", to: "/reports" },
  { label: "Settings", to: "/settings" }
];

export function AppLayout() {
  const userQuery = useQuery({
    queryKey: ["current-user"],
    queryFn: fetchCurrentUser,
    retry: false
  });
  const isAuthenticated = Boolean(userQuery.data);

  return (
    <div className="min-h-screen bg-field text-ink">
      <aside className="fixed inset-y-0 left-0 hidden w-72 border-r border-stone-300 bg-white px-5 py-6 lg:block">
        <div className="mb-8">
          <p className="text-sm font-semibold uppercase tracking-wide text-garuda">Garuda</p>
          <h1 className="mt-1 text-xl font-semibold">Investigation Copilot</h1>
          <p className="mt-2 text-sm text-stone-600">Explainable crime intelligence for Karnataka State Police.</p>
        </div>
        {isAuthenticated && (
          <nav className="space-y-1" aria-label="Primary navigation">
            {navItems.map((item) => (
              <NavLink
                key={item.to}
                to={item.to}
                className={({ isActive }) =>
                  [
                    "block rounded-md px-3 py-2 text-sm font-medium focus-ring",
                    isActive ? "bg-garuda text-white" : "text-stone-700 hover:bg-stone-100"
                  ].join(" ")
                }
                end={item.to === "/"}
              >
                {item.label}
              </NavLink>
            ))}
          </nav>
        )}
        <div className="mt-6">
          <AuthPanel />
        </div>
      </aside>
      <div className="lg:pl-72">
        <header className="sticky top-0 z-10 border-b border-stone-300 bg-white/95 px-4 py-3 backdrop-blur lg:px-8">
          <div className="flex flex-col gap-3 md:flex-row md:items-center md:justify-between">
            <div>
              <p className="text-xs font-semibold uppercase tracking-wide text-garuda">Command center</p>
              <p className="text-sm text-stone-600">Evidence-backed intelligence, analytics, and investigation workflow.</p>
            </div>
            <div className="flex items-center gap-2">
              <input
                className="focus-ring w-full rounded-md border border-stone-300 bg-white px-3 py-2 text-sm md:w-80"
                placeholder="Global search by FIR, person, location"
                aria-label="Global search"
              />
              <button className="focus-ring rounded-md bg-ink px-4 py-2 text-sm font-semibold text-white">Search</button>
            </div>
          </div>
        </header>
        <main className="px-4 py-6 lg:px-8">
          {isAuthenticated ? (
            <Outlet />
          ) : (
            <StatusMessage
              title="Secure access required"
              message="Sign in from the left sidebar to access Garuda investigation data, AI Copilot, analytics, reports, and audit-backed workflows."
            />
          )}
        </main>
      </div>
    </div>
  );
}
