import EmptyState from "../components/EmptyState.jsx";

export default function LiveMode() {
  return (
    <EmptyState
      title="Live mode"
      body="Voice command controls will appear here after local speech-to-text is connected."
    />
  );
}

