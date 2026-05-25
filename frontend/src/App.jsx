import Dashboard from "./screens/Dashboard.jsx";
import LiveMode from "./screens/LiveMode.jsx";
import ModelEditor from "./screens/ModelEditor.jsx";

const screens = [
  { label: "Dashboard", component: Dashboard },
  { label: "Live Mode", component: LiveMode },
  { label: "Model Editor", component: ModelEditor },
];

export default function App() {
  return (
    <main className="mx-auto flex min-h-screen max-w-6xl flex-col gap-6 px-6 py-8">
      <header>
        <p className="text-sm font-medium uppercase tracking-wide text-teal-700">MsgFinder</p>
        <h1 className="mt-2 text-3xl font-semibold">Local message intelligence</h1>
      </header>
      <section className="grid gap-4 md:grid-cols-3">
        {screens.map(({ label, component: Screen }) => (
          <Screen key={label} title={label} />
        ))}
      </section>
    </main>
  );
}

