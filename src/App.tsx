import { Fragment, useState } from 'react'

// Index 2 ("Deep Woods") switches the hero content into dark mode (#182C41).
const DARK_VIDEO_INDEX = 2

const VIDEOS = [
  {
    label: 'Still Waters',
    src: 'https://assets.mixkit.co/videos/preview/mixkit-waves-in-the-water-1164-large.mp4',
    fallback: 'linear-gradient(160deg, #0b2a4a 0%, #144a73 45%, #081a30 100%)',
  },
  {
    label: 'Golden Bloom',
    src: 'https://assets.mixkit.co/videos/preview/mixkit-tree-with-yellow-flowers-1173-large.mp4',
    fallback: 'linear-gradient(160deg, #6d4f22 0%, #b8863c 50%, #3a2c12 100%)',
  },
  {
    label: 'Deep Woods',
    src: 'https://assets.mixkit.co/videos/preview/mixkit-forest-stream-in-the-sunlight-529-large.mp4',
    fallback: 'linear-gradient(160deg, #e3ecdf 0%, #bccfb4 50%, #94ab8b 100%)',
  },
  {
    label: 'Mountain Air',
    src: 'https://assets.mixkit.co/videos/preview/mixkit-going-down-a-curved-highway-through-a-mountain-range-41576-large.mp4',
    fallback: 'linear-gradient(160deg, #26343f 0%, #46606f 50%, #16212b 100%)',
  },
]

const NAV_LINKS = ['Method', 'Sessions', 'Stories', 'About']

const STATS = [
  '60+ Deep Sessions',
  '12,000+ Creators',
  '4.8 User Satisfaction',
  'Intentional-First Design',
]

export default function App() {
  const [activeVideo, setActiveVideo] = useState(0)
  const [isTransitioning, setIsTransitioning] = useState(false)
  const [menuOpen, setMenuOpen] = useState(false)

  const isDark = activeVideo === DARK_VIDEO_INDEX
  const heroText = isDark ? 'text-[#182C41]' : 'text-white'

  const switchVideo = (index: number) => {
    if (index === activeVideo || isTransitioning) return
    setActiveVideo(index)
    setIsTransitioning(true)
    window.setTimeout(() => setIsTransitioning(false), 1000)
  }

  return (
    <section className="relative w-full h-screen overflow-hidden bg-black">
      {/* Background videos — stacked, crossfaded via opacity. Each sits on a
          themed gradient so nothing flashes black while footage streams in. */}
      {VIDEOS.map((video, i) => (
        <div
          key={video.label}
          aria-hidden="true"
          className={`absolute inset-0 transition-opacity duration-1000 ease-in-out ${
            i === activeVideo ? 'opacity-100' : 'opacity-0'
          }`}
          style={{ background: video.fallback }}
        >
          <video
            className="h-full w-full object-cover"
            src={video.src}
            autoPlay
            muted
            loop
            playsInline
            preload={i === 0 ? 'auto' : 'metadata'}
          />
        </div>
      ))}

      {/* Soft vignette so the always-white navbar and stats stay legible on light footage */}
      <div className="absolute inset-0 bg-gradient-to-b from-black/30 via-transparent to-black/40" />

      <div className="relative z-10 flex h-full flex-col">
        {/* Navbar — always white, regardless of active video */}
        <header className="flex items-center justify-between px-5 py-5 sm:px-10 sm:py-6">
          <a href="/" className="text-lg font-semibold tracking-tight text-white">
            NewtonCandle
          </a>

          <nav className="liquid-glass hidden items-center gap-8 rounded-full px-8 py-3 md:flex">
            {NAV_LINKS.map((link) => (
              <a
                key={link}
                href="#"
                className="text-sm text-white/80 transition-colors hover:text-white"
              >
                {link}
              </a>
            ))}
          </nav>

          <a
            href="#"
            className="hidden text-sm font-medium text-white/90 transition-colors hover:text-white md:block"
          >
            Sign In
          </a>

          {/* Hamburger — mobile only */}
          <button
            type="button"
            aria-label={menuOpen ? 'Close menu' : 'Open menu'}
            aria-expanded={menuOpen}
            onClick={() => setMenuOpen((open) => !open)}
            className="text-white md:hidden"
          >
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round">
              {menuOpen ? (
                <>
                  <line x1="5" y1="5" x2="19" y2="19" />
                  <line x1="19" y1="5" x2="5" y2="19" />
                </>
              ) : (
                <>
                  <line x1="4" y1="7" x2="20" y2="7" />
                  <line x1="4" y1="12" x2="20" y2="12" />
                  <line x1="4" y1="17" x2="20" y2="17" />
                </>
              )}
            </svg>
          </button>
        </header>

        {menuOpen && (
          <nav className="absolute left-5 right-5 top-16 z-20 flex flex-col gap-1 rounded-2xl border border-white/15 bg-[#0b1622]/90 p-4 backdrop-blur-md md:hidden">
            {NAV_LINKS.map((link) => (
              <a
                key={link}
                href="#"
                onClick={() => setMenuOpen(false)}
                className="rounded-lg px-3 py-2 text-sm text-white/90 transition-colors hover:bg-white/10 hover:text-white"
              >
                {link}
              </a>
            ))}
          </nav>
        )}

        {/* Hero content — transitions to #182C41 when "Deep Woods" is active */}
        <main className="flex flex-col items-center px-4 pt-8 text-center sm:pt-12 md:pt-14">
          <div
            className={`liquid-glass rounded-full px-4 py-1.5 text-xs sm:text-sm transition-colors duration-700 ${heroText}`}
          >
            Over 10,000 minds already finding their clarity
          </div>

          <h1
            className={`mt-6 max-w-4xl text-4xl font-medium tracking-tight leading-[1.1] transition-colors duration-700 sm:text-5xl md:text-7xl lg:text-[5.5rem] ${heroText}`}
          >
            Clarity in an Endlessly
            <br />
            Noisy Universe
          </h1>

          <p
            className={`mt-5 max-w-xl text-sm leading-relaxed transition-colors duration-700 sm:text-base ${
              isDark ? 'text-[#182C41]/80' : 'text-white/80'
            }`}
          >
            Rise above the chaos of pings, infinite scrolling, and relentless demands. Discover
            how to protect your presence and create with intention.
          </p>

          <form
            onSubmit={(e) => e.preventDefault()}
            className="liquid-glass mt-8 flex w-full max-w-[320px] items-center gap-2 rounded-full p-1.5 pl-5 sm:max-w-sm"
          >
            <input
              type="email"
              required
              placeholder="Your Best Email"
              className={`min-w-0 flex-1 bg-transparent text-sm outline-none transition-colors duration-700 ${
                isDark
                  ? 'text-[#182C41] placeholder:text-[#182C41]/60'
                  : 'text-white placeholder:text-white/60'
              }`}
            />
            <button
              type="submit"
              className={`shrink-0 rounded-full px-4 py-2.5 text-sm font-medium transition-colors duration-700 sm:px-5 ${
                isDark ? 'bg-[#182C41] text-white' : 'bg-white text-black'
              }`}
            >
              Get Early Access
            </button>
          </form>

          {/* Video switcher */}
          <div className="mt-10 flex items-center gap-6 sm:gap-8">
            {VIDEOS.map((video, i) => (
              <button
                key={video.label}
                type="button"
                onClick={() => switchVideo(i)}
                className={`border-b-2 pb-1 text-xs font-medium transition-all duration-700 sm:text-sm ${heroText} ${
                  i === activeVideo
                    ? isDark
                      ? 'border-[#182C41] opacity-100'
                      : 'border-white opacity-100'
                    : 'border-transparent opacity-50 hover:opacity-80'
                }`}
              >
                {video.label}
              </button>
            ))}
          </div>
        </main>

        <div className="flex-1" />

        {/* Bottom stats — always white */}
        <footer
          className="flex flex-wrap items-center justify-center gap-x-4 gap-y-2 px-4 pb-6 text-xs text-white/70 sm:pb-8 sm:text-sm"
          style={{ fontFamily: 'system-ui, sans-serif' }}
        >
          {STATS.map((stat, i) => (
            <Fragment key={stat}>
              {i > 0 && <span className="hidden text-white/30 sm:inline">|</span>}
              <span>{stat}</span>
            </Fragment>
          ))}
        </footer>
      </div>
    </section>
  )
}
