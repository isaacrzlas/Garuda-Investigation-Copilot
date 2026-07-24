import React from "react";
import ReactDOM from "react-dom/client";
import { QueryClient, QueryClientProvider } from "@tanstack/react-query";
import { createBrowserRouter, RouterProvider } from "react-router-dom";

import { AppLayout } from "./components/layout/AppLayout";
import { AnalyticsPage } from "./pages/Analytics/AnalyticsPage";
import { CaseDetailsPage } from "./pages/CaseDetails/CaseDetailsPage";
import { CaseSearchPage } from "./pages/CaseSearch/CaseSearchPage";
import { CopilotPage } from "./pages/Copilot/CopilotPage";
import { DashboardPage } from "./pages/Dashboard/DashboardPage";
import { NetworkPage } from "./pages/Network/NetworkPage";
import { ReportsPage } from "./pages/Reports/ReportsPage";
import { SettingsPage } from "./pages/Settings/SettingsPage";
import "./styles.css";

const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      retry: 1,
      staleTime: 60_000
    }
  }
});

const router = createBrowserRouter([
  {
    path: "/",
    element: <AppLayout />,
    children: [
      { index: true, element: <DashboardPage /> },
      { path: "copilot", element: <CopilotPage /> },
      { path: "cases", element: <CaseSearchPage /> },
      { path: "cases/:caseId", element: <CaseDetailsPage /> },
      { path: "analytics", element: <AnalyticsPage /> },
      { path: "network", element: <NetworkPage /> },
      { path: "reports", element: <ReportsPage /> },
      { path: "settings", element: <SettingsPage /> }
    ]
  }
]);

ReactDOM.createRoot(document.getElementById("root") as HTMLElement).render(
  <React.StrictMode>
    <QueryClientProvider client={queryClient}>
      <RouterProvider router={router} />
    </QueryClientProvider>
  </React.StrictMode>
);
