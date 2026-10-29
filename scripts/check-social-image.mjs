import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import yaml from 'js-yaml';
import sharp from 'sharp';

const { metadata } = yaml.load(readFileSync('src/config.yaml', 'utf8'));
const image = metadata.openGraph.images[0];
assert.equal(image.url, '~/assets/images/abm-prospector-social.png', 'Use the ABM social card, not the template image');
const dimensions = await sharp(image.url.replace('~/', 'src/')).metadata();
assert.equal(dimensions.width, 1200);
assert.equal(dimensions.height, 630);
assert.equal(image.width, dimensions.width);
assert.equal(image.height, dimensions.height);
assert.ok(
  !JSON.stringify(metadata.twitter).includes('arthelokyo'),
  'Do not attribute sharing cards to the template author'
);
console.log('PASS: branded 1200 × 630 social image and no template social attribution');
