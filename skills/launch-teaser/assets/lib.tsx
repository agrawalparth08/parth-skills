import React from 'react';
import {
  AbsoluteFill,
  Img,
  Sequence,
  interpolate,
  spring,
  useCurrentFrame,
  useVideoConfig,
  Easing,
  staticFile,
} from 'remotion';

export const FPS = 30;

export const SANS =
  "'Helvetica Neue', -apple-system, 'Segoe UI', Arial, sans-serif";
export const MONO = "'SF Mono', Menlo, 'Courier New', monospace";

export const darkTheme = {
  bg: '#07090D',
  ink: '#EDE7DA',
  dim: '#8A93A8',
  red: '#FF4D4F',
  gold: '#D9A441',
  panel: 'rgba(12,16,24,0.92)',
  line: 'rgba(237,231,218,0.16)',
};

export const cineTheme = {
  bg: '#050507',
  ink: '#F7F4EE',
  dim: '#9AA0AE',
  cobalt: '#3D6BFF',
  gold: '#D9A441',
  panel: 'rgba(14,15,20,0.92)',
  line: 'rgba(247,244,238,0.16)',
};

// Sequence helper in seconds
export const Sec: React.FC<{
  from: number;
  dur: number;
  children: React.ReactNode;
}> = ({from, dur, children}) => (
  <Sequence
    from={Math.round(from * FPS)}
    durationInFrames={Math.round(dur * FPS)}
    layout="none"
  >
    {children}
  </Sequence>
);

// Word punch-in: opacity step + spring scale settle. No fades.
export const Stamp: React.FC<{
  children: React.ReactNode;
  delay?: number;
  size?: number;
  color?: string;
  weight?: number;
  spacing?: number;
  style?: React.CSSProperties;
}> = ({children, delay = 0, size = 132, color = '#fff', weight = 800, spacing = -3, style}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = f - delay * fps;
  const s = spring({frame: Math.max(t, 0), fps, config: {damping: 15, stiffness: 230, mass: 0.7}});
  const scale = interpolate(s, [0, 1], [1.24, 1]);
  return (
    <div
      style={{
        opacity: t < 0 ? 0 : 1,
        transform: `scale(${scale})`,
        transformOrigin: '50% 60%',
        fontFamily: SANS,
        fontSize: size,
        fontWeight: weight,
        letterSpacing: spacing,
        color,
        lineHeight: 1.04,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

// Cursor-style left-to-right mask reveal
export const TypeOn: React.FC<{
  children: React.ReactNode;
  delay?: number;
  dur?: number;
  size?: number;
  color?: string;
  weight?: number;
  style?: React.CSSProperties;
}> = ({children, delay = 0, dur = 0.7, size = 54, color = '#fff', weight = 500, style}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const p = interpolate(f, [delay * fps, (delay + dur) * fps], [0, 100], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <div
      style={{
        clipPath: `inset(-10% ${100 - p}% -10% 0)`,
        fontFamily: SANS,
        fontSize: size,
        fontWeight: weight,
        color,
        lineHeight: 1.25,
        ...style,
      }}
    >
      {children}
    </div>
  );
};

export const CountUp: React.FC<{
  to: number;
  from?: number;
  delay?: number;
  dur?: number;
  suffix?: string;
  prefix?: string;
  size?: number;
  color?: string;
  weight?: number;
  locale?: boolean;
  style?: React.CSSProperties;
}> = ({to, from = 0, delay = 0, dur = 1.4, suffix = '', prefix = '', size = 120, color = '#fff', weight = 800, locale = true, style}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const v = interpolate(f, [delay * fps, (delay + dur) * fps], [from, to], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.quad),
  });
  const n = Math.round(v);
  return (
    <div
      style={{
        fontFamily: SANS,
        fontVariantNumeric: 'tabular-nums',
        fontSize: size,
        fontWeight: weight,
        color,
        letterSpacing: -2,
        ...style,
      }}
    >
      {prefix}
      {locale ? n.toLocaleString() : String(n)}
      {suffix}
    </div>
  );
};

// Ken Burns over a static asset. from/to: {s, x, y} (scale, px offsets)
export const KenBurns: React.FC<{
  src: string;
  dur: number;
  from?: {s: number; x: number; y: number};
  to?: {s: number; x: number; y: number};
  dim?: number;
  blur?: number;
  pos?: string;
}> = ({src, dur, from = {s: 1, x: 0, y: 0}, to = {s: 1.1, x: 0, y: 0}, dim = 0, blur = 0, pos = '50% 50%'}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [0, dur * FPS], [0, 1], {
    extrapolateRight: 'clamp',
    easing: Easing.inOut(Easing.cubic),
  });
  const s = from.s + (to.s - from.s) * p;
  const x = from.x + (to.x - from.x) * p;
  const y = from.y + (to.y - from.y) * p;
  return (
    <AbsoluteFill style={{overflow: 'hidden', backgroundColor: '#000'}}>
      <Img
        src={staticFile(src)}
        style={{
          width: '100%',
          height: '100%',
          objectFit: 'cover',
          objectPosition: pos,
          transform: `scale(${s}) translate(${x}px, ${y}px)`,
          filter: blur ? `blur(${blur}px)` : undefined,
        }}
      />
      {dim > 0 ? (
        <AbsoluteFill style={{backgroundColor: `rgba(0,0,0,${dim})`}} />
      ) : null}
    </AbsoluteFill>
  );
};

// Cinematic lower scrim so type stays legible over light backgrounds
export const Scrim: React.FC<{height?: number; opacity?: number}> = ({height = 480, opacity = 0.88}) => (
  <div
    style={{
      position: 'absolute',
      left: 0,
      right: 0,
      bottom: 0,
      height,
      background: `linear-gradient(to top, rgba(5,7,11,${opacity}) 0%, rgba(5,7,11,${opacity * 0.75}) 40%, rgba(5,7,11,0) 100%)`,
      pointerEvents: 'none',
    }}
  />
);

export const Vignette: React.FC<{strength?: number}> = ({strength = 0.55}) => (
  <AbsoluteFill
    style={{
      background: `radial-gradient(ellipse at center, rgba(0,0,0,0) 55%, rgba(0,0,0,${strength}) 100%)`,
      pointerEvents: 'none',
    }}
  />
);

const NOISE_URI =
  "url(\"data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='240' height='240'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='0.9' numOctaves='2'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)' opacity='0.5'/%3E%3C/svg%3E\")";

export const Grain: React.FC<{opacity?: number}> = ({opacity = 0.07}) => {
  const f = useCurrentFrame();
  const jx = (f * 37) % 240;
  const jy = (f * 61) % 240;
  return (
    <AbsoluteFill
      style={{
        backgroundImage: NOISE_URI,
        backgroundPosition: `${jx}px ${jy}px`,
        opacity,
        mixBlendMode: 'overlay',
        pointerEvents: 'none',
      }}
    />
  );
};

// Horizontal scrolling mono ticker
export const Ticker: React.FC<{
  items: string[];
  y: number;
  speed?: number;
  color?: string;
  size?: number;
}> = ({items, y, speed = 90, color = 'rgba(237,231,218,0.55)', size = 26}) => {
  const f = useCurrentFrame();
  const text = items.join('   ·   ');
  const x = -((f / FPS) * speed) % 2400;
  return (
    <div
      style={{
        position: 'absolute',
        top: y,
        left: 0,
        right: 0,
        overflow: 'hidden',
        whiteSpace: 'nowrap',
        fontFamily: MONO,
        fontSize: size,
        color,
        letterSpacing: 1,
      }}
    >
      <div style={{transform: `translateX(${x}px)`}}>
        {text}   ·   {text}   ·   {text}
      </div>
    </div>
  );
};

// Redacted name block with optional pulse ring
export const Redacted: React.FC<{
  width?: number;
  pulse?: boolean;
  delay?: number;
  label?: string;
}> = ({width = 220, pulse = false, delay = 0, label}) => {
  const f = useCurrentFrame();
  const {fps} = useVideoConfig();
  const t = Math.max(0, f - delay * fps);
  const pulseOn = pulse ? 0.35 + 0.3 * Math.max(0, Math.sin((t / fps) * Math.PI * 1.4)) : 0;
  return (
    <span style={{display: 'inline-flex', alignItems: 'center', gap: 10}}>
      <span
        style={{
          display: 'inline-block',
          width,
          height: 26,
          borderRadius: 4,
          background:
            'repeating-linear-gradient(45deg, rgba(237,231,218,0.28) 0 8px, rgba(237,231,218,0.14) 8px 16px)',
          boxShadow: pulse ? `0 0 0 3px rgba(255,77,79,${pulseOn})` : undefined,
        }}
      />
      <svg width="18" height="20" viewBox="0 0 18 20">
        <rect x="2" y="9" width="14" height="10" rx="2" fill="rgba(237,231,218,0.75)" />
        <path
          d="M5 9 V6 a4 4 0 0 1 8 0 V9"
          stroke="rgba(237,231,218,0.75)"
          strokeWidth="2.4"
          fill="none"
        />
      </svg>
      {label ? (
        <span style={{fontFamily: MONO, fontSize: 22, color: 'rgba(237,231,218,0.5)'}}>
          {label}
        </span>
      ) : null}
    </span>
  );
};

// Draws a horizontal rule left-to-right
export const RuleDraw: React.FC<{
  width: number;
  delay?: number;
  dur?: number;
  color?: string;
  thickness?: number;
}> = ({width, delay = 0, dur = 0.6, color = '#D9A441', thickness = 4}) => {
  const f = useCurrentFrame();
  const p = interpolate(f, [delay * FPS, (delay + dur) * FPS], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return <div style={{width: width * p, height: thickness, background: color, borderRadius: 2}} />;
};

// Global slow push on children (2 percent scale over its sequence)
export const SlowPush: React.FC<{dur: number; amount?: number; children: React.ReactNode}> = ({
  dur,
  amount = 0.02,
  children,
}) => {
  const f = useCurrentFrame();
  const s = 1 + amount * Math.min(1, f / (dur * FPS));
  return (
    <AbsoluteFill style={{transform: `scale(${s})`, transformOrigin: '50% 50%'}}>
      {children}
    </AbsoluteFill>
  );
};
