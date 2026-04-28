import { Component, OnInit, inject } from '@angular/core';
import { CommonModule, DatePipe } from '@angular/common';
import { SecurityLogService } from './services/security-log';

@Component({
  selector: 'app-root',
  imports: [DatePipe],
  templateUrl: './app.html',
  styleUrl: './app.css',
})
export class App implements OnInit {
  private logService = inject(SecurityLogService);
  logs: any[] = [];

  ngOnInit() {
    this.fetchLogs();
  }

  fetchLogs() {
    this.logService.getLogs().subscribe({
      next: (data) => (this.logs = data),
      error: (err) => console.error('Error conectando con el Backend:', err),
    });
  }
}
