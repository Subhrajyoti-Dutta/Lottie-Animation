// Video 013's own props. Register each element type with a name that starts with x, for example:
//
//   registerElement('x013_rock', (el, p, t, lt) => (
//     <svg style={{ position: 'absolute', overflow: 'visible' }} width={1} height={1}>
//       <circle r={kf(el.r, p, 80)} fill={C.paper} />
//     </svg>
//   ));
//
// el = the element from scenes.json (x, y, opacity, at, until are handled by the engine),
// p = scene progress 0..1 (use kf(value, p, default) for keyframed values), t = video seconds,
// lt = seconds since the element appeared. Draw centred on (0, 0). Flat shapes, palette colours only,
// light from the top right, no faces on props, no blur.
import React from 'react';
import { registerElement } from '../../shared/engine/registry';
import { kf } from '../../shared/engine/kf';
import { C, col } from '../../shared/brand/palette';

export const _unused = [React, registerElement, kf, C, col];
