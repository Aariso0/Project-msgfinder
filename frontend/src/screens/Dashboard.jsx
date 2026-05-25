import EmptyState from "../components/EmptyState.jsx";

export default function Dashboard() {
  return (
    <EmptyState
      title="Important messages"
      body="Important local messages will appear here after the parser and classifier are connected."
    />
  );
}

