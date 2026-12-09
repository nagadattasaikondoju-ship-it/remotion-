import React from 'react';
import { Composition } from 'remotion';
import { Reel } from './Reel';
import { FPS, FRAMES } from './timeline';

export const Root: React.FC = () => (
  <Composition id="SageKollur" component={Reel} durationInFrames={FRAMES} fps={FPS} width={1080} height={1920} />
);
