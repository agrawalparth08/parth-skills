/**
 * Launch-teaser skeleton. Pair with lib.tsx (same folder) inside a Remotion v4 project:
 *   npx create-video@latest (blank).
 * Assets go in <project>/public/ (staticFile). Register in Root.tsx:
 *   <Composition id="Teaser" component={Teaser} durationInFrames={Math.round(DUR * FPS)}
 *     fps={FPS} width={1920} height={1080} />
 * Render loop: proof (--scale=0.5 --crf=28) -> extract frames -> fix -> final (--crf=17).
 */
import React from 'react';
import {AbsoluteFill, Audio, staticFile} from 'remotion';
import {
  FPS, MONO, SANS, Sec, Stamp, TypeOn, CountUp, KenBurns, Scrim, Grain, Vignette,
  SlowPush, darkTheme as DARK,
} from './lib';

// ---- One-line rename. Never hardcode the brand in beats. ----
const BRAND = 'YOUR PRODUCT NAME';
const DUR = 44; // seconds; 35-50 is the band

// Every on-screen number must come from the verified-claims list in the brief.
const CLAIMS = {
  bigCounter: 12345,
};

const Center: React.FC<{children: React.ReactNode}> = ({children}) => (
  <AbsoluteFill style={{alignItems: 'center', justifyContent: 'center', textAlign: 'center', flexDirection: 'column', padding: 120}}>
    {children}
  </AbsoluteFill>
);

export const Teaser: React.FC = () => {
  const C = DARK; // or import cineTheme from lib.tsx, or add your own palette
  return (
    <AbsoluteFill style={{backgroundColor: C.bg}}>
      <Audio src={staticFile('audio/dark_bed.wav')} />

      {/* HOOK (0-2.5s): the strongest 2 seconds you have. Type stamp or full-bleed beauty. */}
      <Sec from={0} dur={2.5}>
        <SlowPush dur={2.5}>
          <Center>
            <Stamp delay={0.15} size={168} color={C.ink}>HOOK LINE</Stamp>
            <TypeOn delay={1.2} dur={0.7} size={56} color={C.dim}>the quieter second thought.</TypeOn>
          </Center>
        </SlowPush>
      </Sec>

      {/* EVIDENCE (2.5-~28s): hard-cut beats. Real UI capture + Scrim under any type on light bg. */}
      <Sec from={2.5} dur={3.2}>
        <KenBurns src="captures/your_ui.png" dur={3.2} from={{s: 1.04, x: 0, y: 0}} to={{s: 1.12, x: -10, y: -6}} dim={0.25} />
        <Scrim />
        <div style={{position: 'absolute', left: 64, bottom: 96}}>
          <Stamp delay={0.25} size={76} color={C.ink}>What the viewer is seeing.</Stamp>
        </div>
        <Vignette />
      </Sec>

      <Sec from={5.7} dur={3}>
        <AbsoluteFill style={{background: C.bg}} />
        <Center>
          <CountUp to={CLAIMS.bigCounter} delay={0.2} dur={1.8} size={170} color={C.ink} />
          <div style={{fontFamily: SANS, fontSize: 46, color: C.dim}}>what the number is</div>
        </Center>
      </Sec>

      {/* ...more beats: ledger rows, slop wall, variant wall, fatigue clock, language cycle,
          split-screen, per the beat sheet. Keep each beat 2.4-4.5s. Product name by midpoint. */}

      {/* END CARD (last 2-3s, HOLDS static so the loop/last-frame carries the CTA) */}
      <Sec from={DUR - 3} dur={3}>
        <AbsoluteFill style={{background: C.bg}} />
        <Center>
          <div style={{fontFamily: MONO, fontSize: 30, letterSpacing: 8, color: C.gold, marginBottom: 30}}>KICKER LINE</div>
          <Stamp delay={0.1} size={124} color={C.ink}>{BRAND}</Stamp>
          <TypeOn delay={0.6} dur={0.55} size={52} color={C.ink} weight={600} style={{marginTop: 40}}>The one CTA.</TypeOn>
        </Center>
        <Grain opacity={0.05} />
      </Sec>
    </AbsoluteFill>
  );
};
