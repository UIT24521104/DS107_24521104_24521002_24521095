export default function Footer() {
  return (
    <footer className="mt-16 border-t border-sage-200 bg-cream-50">
      <div className="mx-auto max-w-6xl px-4 py-8 sm:px-6">
        <div className="flex flex-col items-center justify-between gap-4 sm:flex-row">
          <p className="text-sm text-sage-500">
            © 2026 DS107 Shop Demo — Product Analytics Platform
          </p>
          <p className="text-sm text-sage-400">
            FastAPI + React + LightGBM
          </p>
        </div>
      </div>
    </footer>
  );
}
