/* ============================================================
   SMS — School Management System
   Main JavaScript
   ============================================================ */

'use strict';

/* ── Theme Management ── */
const Theme = {
  KEY: 'sms-theme',
  init() {
    const saved = localStorage.getItem(this.KEY) || 'dark';
    this.apply(saved);
  },
  apply(theme) {
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem(this.KEY, theme);
    document.querySelectorAll('.theme-toggle').forEach(el => {
      el.classList.toggle('on', theme === 'light');
    });
  },
  toggle() {
    const current = localStorage.getItem(this.KEY) || 'dark';
    this.apply(current === 'dark' ? 'light' : 'dark');
  }
};

/* ── Sidebar ── */
const Sidebar = {
  init() {
    const hamburger = document.getElementById('sidebar-hamburger');
    const overlay   = document.getElementById('sidebar-overlay');
    const sidebar   = document.getElementById('sidebar');
    if (hamburger) hamburger.addEventListener('click', () => this.open());
    if (overlay)   overlay.addEventListener('click', () => this.close());
  },
  open() {
    document.getElementById('sidebar')?.classList.add('open');
    document.getElementById('sidebar-overlay')?.classList.add('show');
    document.body.style.overflow = 'hidden';
  },
  close() {
    document.getElementById('sidebar')?.classList.remove('open');
    document.getElementById('sidebar-overlay')?.classList.remove('show');
    document.body.style.overflow = '';
  }
};

/* ── Dropdown ── */
const Dropdown = {
  init() {
    document.addEventListener('click', e => {
      const trigger = e.target.closest('[data-dropdown]');
      if (trigger) {
        e.stopPropagation();
        const menuId = trigger.dataset.dropdown;
        const menu = document.getElementById(menuId);
        if (menu) {
          const isOpen = menu.classList.contains('open');
          this.closeAll();
          if (!isOpen) menu.classList.add('open');
        }
        return;
      }
      this.closeAll();
    });
  },
  closeAll() {
    document.querySelectorAll('.dropdown-menu.open').forEach(m => m.classList.remove('open'));
  }
};

/* ── Modal ── */
const Modal = {
  open(id) {
    const overlay = document.getElementById(id);
    if (overlay) {
      overlay.classList.add('open');
      document.body.style.overflow = 'hidden';
      overlay.addEventListener('click', e => {
        if (e.target === overlay) this.close(id);
      }, { once: true });
    }
  },
  close(id) {
    const overlay = document.getElementById(id);
    if (overlay) {
      overlay.classList.remove('open');
      document.body.style.overflow = '';
    }
  },
  init() {
    document.querySelectorAll('[data-modal-open]').forEach(btn => {
      btn.addEventListener('click', () => this.open(btn.dataset.modalOpen));
    });
    document.querySelectorAll('[data-modal-close]').forEach(btn => {
      btn.addEventListener('click', () => this.close(btn.dataset.modalClose));
    });
  }
};

/* ── Password Visibility Toggle ── */
const PasswordToggle = {
  init() {
    document.querySelectorAll('[data-pw-toggle]').forEach(btn => {
      btn.addEventListener('click', () => {
        const targetId = btn.dataset.pwToggle;
        const input = document.getElementById(targetId);
        if (!input) return;
        const isText = input.type === 'text';
        input.type = isText ? 'password' : 'text';
        const eyeOpen  = btn.querySelector('.eye-open');
        const eyeClose = btn.querySelector('.eye-close');
        if (eyeOpen)  eyeOpen.style.display  = isText ? 'block' : 'none';
        if (eyeClose) eyeClose.style.display = isText ? 'none'  : 'block';
      });
    });
  }
};

/* ── Password Strength Indicator ── */
const PasswordStrength = {
  init() {
    document.querySelectorAll('[data-pw-strength]').forEach(input => {
      const targetId = input.dataset.pwStrength;
      const container = document.getElementById(targetId);
      if (!container) return;
      const bars  = container.querySelectorAll('.pw-bar');
      const label = container.querySelector('.pw-strength-label');
      input.addEventListener('input', () => {
        const score = this.score(input.value);
        this.render(bars, label, score);
      });
    });
  },
  score(pw) {
    if (!pw) return 0;
    let s = 0;
    if (pw.length >= 8)  s++;
    if (pw.length >= 12) s++;
    if (/[A-Z]/.test(pw) && /[a-z]/.test(pw)) s++;
    if (/\d/.test(pw))   s++;
    if (/[^A-Za-z0-9]/.test(pw)) s++;
    return Math.min(s, 4);
  },
  render(bars, label, score) {
    const levels = ['', 'Weak', 'Fair', 'Good', 'Strong'];
    const classes = ['', 'filled-weak', 'filled-medium', 'filled-medium', 'filled-strong'];
    bars.forEach((bar, i) => {
      bar.className = 'pw-bar';
      if (i < score) bar.classList.add(classes[score]);
    });
    if (label) {
      label.textContent = score > 0 ? `Strength: ${levels[score]}` : '';
      label.style.color = score <= 1 ? 'var(--clr-red)' : score <= 2 ? 'var(--clr-yellow)' : 'var(--clr-emerald)';
    }
  }
};

/* ── Alerts Auto-dismiss ── */
const Alerts = {
  init() {
    document.querySelectorAll('.alert[data-dismiss]').forEach(alert => {
      const delay = parseInt(alert.dataset.dismiss) || 5000;
      setTimeout(() => {
        alert.style.transition = 'opacity .4s, transform .4s';
        alert.style.opacity = '0';
        alert.style.transform = 'translateY(-8px)';
        setTimeout(() => alert.remove(), 400);
      }, delay);
    });
    document.querySelectorAll('.alert-close').forEach(btn => {
      btn.addEventListener('click', () => {
        const alert = btn.closest('.alert');
        if (alert) {
          alert.style.transition = 'opacity .3s';
          alert.style.opacity = '0';
          setTimeout(() => alert.remove(), 300);
        }
      });
    });
  }
};

/* ── Tabs ── */
const Tabs = {
  init() {
    document.querySelectorAll('.tabs').forEach(tabGroup => {
      const buttons = tabGroup.querySelectorAll('.tab-btn');
      buttons.forEach(btn => {
        btn.addEventListener('click', () => {
          buttons.forEach(b => b.classList.remove('active'));
          btn.classList.add('active');
          const panelId = btn.dataset.tab;
          const parent = tabGroup.parentElement;
          parent.querySelectorAll('.tab-panel').forEach(p => {
            p.style.display = p.id === panelId ? 'block' : 'none';
          });
        });
      });
    });
  }
};

/* ── Sortable Table Headers ── */
const Tables = {
  init() {
    document.querySelectorAll('th.sortable').forEach(th => {
      th.addEventListener('click', () => {
        const table = th.closest('table');
        const index = [...th.parentElement.children].indexOf(th);
        const tbody = table.querySelector('tbody');
        const rows  = [...tbody.querySelectorAll('tr')];
        const asc   = th.dataset.sortDir !== 'asc';
        th.dataset.sortDir = asc ? 'asc' : 'desc';

        table.querySelectorAll('th.sortable').forEach(h => {
          h.querySelector('.sort-icon')?.remove();
        });
        const icon = document.createElement('span');
        icon.className = 'sort-icon';
        icon.style.cssText = 'margin-left:4px;font-size:10px;';
        icon.textContent = asc ? '▲' : '▼';
        th.appendChild(icon);

        rows.sort((a, b) => {
          const av = a.children[index]?.textContent.trim() || '';
          const bv = b.children[index]?.textContent.trim() || '';
          return asc ? av.localeCompare(bv, undefined, { numeric: true })
                     : bv.localeCompare(av, undefined, { numeric: true });
        });
        rows.forEach(r => tbody.appendChild(r));
      });
    });
  }
};

/* ── Progress Bars animate on load ── */
const ProgressBars = {
  init() {
    document.querySelectorAll('.progress-fill[data-width]').forEach(bar => {
      bar.style.width = '0%';
      setTimeout(() => {
        bar.style.width = bar.dataset.width + '%';
      }, 200);
    });
  }
};

/* ── Animate stat counters ── */
const StatCounters = {
  init() {
    const counters = document.querySelectorAll('.stat-value[data-count]');
    if (!counters.length) return;
    const observer = new IntersectionObserver(entries => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          this.animate(entry.target);
          observer.unobserve(entry.target);
        }
      });
    }, { threshold: 0.5 });
    counters.forEach(c => observer.observe(c));
  },
  animate(el) {
    const target = parseInt(el.dataset.count);
    const duration = 1000;
    const start = performance.now();
    const step = (now) => {
      const progress = Math.min((now - start) / duration, 1);
      const eased = 1 - Math.pow(1 - progress, 3);
      el.textContent = Math.round(eased * target).toLocaleString();
      if (progress < 1) requestAnimationFrame(step);
    };
    requestAnimationFrame(step);
  }
};

/* ── Toast Notifications ── */
const Toast = {
  container: null,
  init() {
    this.container = document.createElement('div');
    this.container.id = 'toast-container';
    this.container.style.cssText = `
      position:fixed; bottom:24px; right:24px; z-index:9999;
      display:flex; flex-direction:column; gap:12px; pointer-events:none;
    `;
    document.body.appendChild(this.container);
  },
  show(message, type = 'info', duration = 4000) {
    const colors = {
      success: 'var(--clr-emerald)',
      error:   'var(--clr-red)',
      warning: 'var(--clr-orange)',
      info:    'var(--clr-teal)'
    };
    const icons = {
      success: '✓', error: '✕', warning: '⚠', info: 'ℹ'
    };
    const toast = document.createElement('div');
    toast.style.cssText = `
      background: var(--clr-surface);
      border: 1px solid var(--clr-border);
      border-left: 3px solid ${colors[type] || colors.info};
      border-radius: var(--r-md);
      padding: 12px 16px;
      display: flex; align-items: center; gap: 10px;
      font-size: 13.5px; color: var(--clr-text);
      box-shadow: var(--shadow-lg);
      pointer-events: all;
      min-width: 260px; max-width: 360px;
      opacity: 0; transform: translateX(20px);
      transition: opacity .3s, transform .3s;
    `;
    toast.innerHTML = `
      <span style="color:${colors[type]};font-weight:700;font-size:15px;">${icons[type]}</span>
      <span style="flex:1;">${message}</span>
    `;
    this.container.appendChild(toast);
    requestAnimationFrame(() => {
      toast.style.opacity = '1';
      toast.style.transform = 'translateX(0)';
    });
    setTimeout(() => {
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(20px)';
      setTimeout(() => toast.remove(), 300);
    }, duration);
  }
};

/* ── Confirm Dialog ── */
const Confirm = {
  show(message, onConfirm, options = {}) {
    const id = 'confirm-modal-' + Date.now();
    const title = options.title || 'Confirm Action';
    const confirmText = options.confirmText || 'Confirm';
    const danger = options.danger !== false;
    const html = `
      <div class="modal-overlay" id="${id}" style="opacity:0;pointer-events:all;transition:opacity .22s ease;">
        <div class="modal" style="max-width:400px;transform:translateY(20px) scale(.97);transition:transform .22s ease;">
          <div class="modal-header">
            <span class="modal-title">${title}</span>
          </div>
          <div class="modal-body">
            <p style="color:var(--clr-text-muted);font-size:14px;">${message}</p>
          </div>
          <div class="modal-footer">
            <button class="btn btn-secondary" id="${id}-cancel">Cancel</button>
            <button class="btn ${danger ? 'btn-danger' : 'btn-primary'}" id="${id}-confirm">${confirmText}</button>
          </div>
        </div>
      </div>`;
    document.body.insertAdjacentHTML('beforeend', html);
    const overlay = document.getElementById(id);
    requestAnimationFrame(() => {
      overlay.style.opacity = '1';
      overlay.querySelector('.modal').style.transform = 'translateY(0) scale(1)';
    });
    const remove = () => {
      overlay.style.opacity = '0';
      setTimeout(() => overlay.remove(), 220);
      document.body.style.overflow = '';
    };
    document.getElementById(`${id}-cancel`).addEventListener('click', remove);
    document.getElementById(`${id}-confirm`).addEventListener('click', () => {
      remove();
      if (onConfirm) onConfirm();
    });
    overlay.addEventListener('click', e => { if (e.target === overlay) remove(); });
    document.body.style.overflow = 'hidden';
  }
};

/* ── Form Validation Helper ── */
const FormValidation = {
  init() {
    document.querySelectorAll('form[data-validate]').forEach(form => {
      form.addEventListener('submit', e => {
        let valid = true;
        form.querySelectorAll('[required]').forEach(field => {
          if (!field.value.trim()) {
            field.classList.add('is-invalid');
            valid = false;
          } else {
            field.classList.remove('is-invalid');
          }
        });
        if (!valid) {
          e.preventDefault();
          Toast.show('Please fill in all required fields.', 'error');
        }
      });
      form.querySelectorAll('[required]').forEach(field => {
        field.addEventListener('input', () => {
          if (field.value.trim()) field.classList.remove('is-invalid');
        });
      });
    });
  }
};

/* ── Active Nav Link ── */
const ActiveNav = {
  init() {
    const path = window.location.pathname;
    document.querySelectorAll('.nav-item[href]').forEach(item => {
      if (item.getAttribute('href') === path) item.classList.add('active');
    });
  }
};

/* ── Timetable print helper ── */
const Timetable = {
  print() {
    window.print();
  }
};

/* ── Result Grade Helper ── */
function gradeClass(pct) {
  if (pct >= 80) return 'badge-emerald';
  if (pct >= 60) return 'badge-teal';
  if (pct >= 40) return 'badge-orange';
  return 'badge-red';
}
function gradeLetter(pct) {
  if (pct >= 90) return 'A+';
  if (pct >= 80) return 'A';
  if (pct >= 70) return 'B';
  if (pct >= 60) return 'C';
  if (pct >= 50) return 'D';
  return 'F';
}

/* ── Init All ── */
document.addEventListener('DOMContentLoaded', () => {
  Theme.init();
  Sidebar.init();
  Dropdown.init();
  Modal.init();
  PasswordToggle.init();
  PasswordStrength.init();
  Alerts.init();
  Tabs.init();
  Tables.init();
  ProgressBars.init();
  StatCounters.init();
  Toast.init();
  FormValidation.init();
  ActiveNav.init();

  // Expose globals for inline handlers
  window.SMS = { Theme, Sidebar, Modal, Toast, Confirm, Timetable };
});
