import { TestBed } from '@angular/core/testing';

import { SecurityLog } from './security-log';

describe('SecurityLog', () => {
  let service: SecurityLog;

  beforeEach(() => {
    TestBed.configureTestingModule({});
    service = TestBed.inject(SecurityLog);
  });

  it('should be created', () => {
    expect(service).toBeTruthy();
  });
});
