import React from 'react';
import { Composition } from 'remotion';
import { FPS, FRAMES, Reel } from './Reel';
export const Root: React.FC = () => <Composition id="Reel3Anim" component={Reel} durationInFrames={FRAMES} fps={FPS} width={1080} height={1920} />;
