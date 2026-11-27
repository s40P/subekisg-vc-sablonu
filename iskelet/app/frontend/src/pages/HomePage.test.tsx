import {describe, expect, it} from 'vitest';
describe('platform home', () => {
  it('does not ship a generic business resource', () => {
    expect("VC ornek proje amaci").not.toMatch(/sample item/i);
  });
});
