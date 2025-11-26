// Main JavaScript for Smart Traffic Management System

document.addEventListener('DOMContentLoaded', function() {
    // Initialize tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function(tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Initialize popovers
    var popoverTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="popover"]'));
    var popoverList = popoverTriggerList.map(function(popoverTriggerEl) {
        return new bootstrap.Popover(popoverTriggerEl);
    });

    // Auto-dismiss alerts after 5 seconds
    var alerts = document.querySelectorAll('.alert:not(.alert-permanent)');
    alerts.forEach(function(alert) {
        setTimeout(function() {
            var bsAlert = new bootstrap.Alert(alert);
            bsAlert.close();
        }, 5000);
    });

    // Form validation
    var forms = document.querySelectorAll('.needs-validation');
    Array.prototype.slice.call(forms).forEach(function(form) {
        form.addEventListener('submit', function(event) {
            if (!form.checkValidity()) {
                event.preventDefault();
                event.stopPropagation();
            }
            form.classList.add('was-validated');
        }, false);
    });

    // Loading states for buttons
    var loadingButtons = document.querySelectorAll('[data-loading]');
    loadingButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            var originalText = button.innerHTML;
            var loadingText = button.getAttribute('data-loading') || 'Loading...';
            
            button.innerHTML = '<i class="fas fa-spinner fa-spin me-2"></i>' + loadingText;
            button.disabled = true;
            
            // Re-enable after form submission or 30 seconds
            setTimeout(function() {
                button.innerHTML = originalText;
                button.disabled = false;
            }, 30000);
        });
    });

    // File upload preview
    var fileInputs = document.querySelectorAll('input[type="file"]');
    fileInputs.forEach(function(input) {
        input.addEventListener('change', function(event) {
            var file = event.target.files[0];
            var preview = document.getElementById(input.id + '_preview');
            
            if (file && preview) {
                var reader = new FileReader();
                reader.onload = function(e) {
                    preview.innerHTML = '<small class="text-muted">Selected: ' + file.name + ' (' + formatFileSize(file.size) + ')</small>';
                };
                reader.readAsText(file);
            }
        });
    });

    // Dark/Light theme toggle (future enhancement)
    var themeToggle = document.getElementById('themeToggle');
    if (themeToggle) {
        themeToggle.addEventListener('click', function() {
            var currentTheme = document.documentElement.getAttribute('data-bs-theme');
            var newTheme = currentTheme === 'dark' ? 'light' : 'dark';
            document.documentElement.setAttribute('data-bs-theme', newTheme);
            localStorage.setItem('theme', newTheme);
        });
    }

    // Smooth scrolling for anchor links
    var anchorLinks = document.querySelectorAll('a[href^="#"]');
    anchorLinks.forEach(function(link) {
        link.addEventListener('click', function(e) {
            var target = document.querySelector(this.getAttribute('href'));
            if (target) {
                e.preventDefault();
                target.scrollIntoView({
                    behavior: 'smooth',
                    block: 'start'
                });
            }
        });
    });

    // Real-time input validation
    var inputs = document.querySelectorAll('input[type="number"]');
    inputs.forEach(function(input) {
        input.addEventListener('input', function() {
            var value = parseFloat(input.value);
            var min = parseFloat(input.getAttribute('min'));
            var max = parseFloat(input.getAttribute('max'));
            
            if (isNaN(value) || value < min || value > max) {
                input.classList.add('is-invalid');
            } else {
                input.classList.remove('is-invalid');
                input.classList.add('is-valid');
            }
        });
    });
});

// Utility functions
function formatFileSize(bytes) {
    if (bytes === 0) return '0 Bytes';
    var k = 1024;
    var sizes = ['Bytes', 'KB', 'MB', 'GB'];
    var i = Math.floor(Math.log(bytes) / Math.log(k));
    return parseFloat((bytes / Math.pow(k, i)).toFixed(2)) + ' ' + sizes[i];
}

function showNotification(message, type = 'info') {
    var notificationContainer = document.getElementById('notifications');
    if (!notificationContainer) {
        notificationContainer = document.createElement('div');
        notificationContainer.id = 'notifications';
        notificationContainer.className = 'position-fixed top-0 end-0 p-3';
        notificationContainer.style.zIndex = '1055';
        document.body.appendChild(notificationContainer);
    }

    var notification = document.createElement('div');
    notification.className = `toast align-items-center text-bg-${type} border-0`;
    notification.setAttribute('role', 'alert');
    notification.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">
                ${message}
            </div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" data-bs-dismiss="toast"></button>
        </div>
    `;

    notificationContainer.appendChild(notification);
    var toast = new bootstrap.Toast(notification);
    toast.show();

    // Remove notification after it's hidden
    notification.addEventListener('hidden.bs.toast', function() {
        notification.remove();
    });
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(function() {
        showNotification('Copied to clipboard!', 'success');
    }).catch(function() {
        showNotification('Failed to copy to clipboard', 'danger');
    });
}

// Traffic level color mapping
var trafficColors = {
    'Low': '#198754',
    'Normal': '#0dcaf0',
    'High': '#ffc107',
    'Heavy': '#dc3545'
};

// Chart theme configuration for Plotly
var plotlyDarkTheme = {
    paper_bgcolor: 'transparent',
    plot_bgcolor: 'transparent',
    font: {
        color: '#ffffff'
    },
    xaxis: {
        gridcolor: '#404040',
        linecolor: '#404040',
        tickcolor: '#404040'
    },
    yaxis: {
        gridcolor: '#404040',
        linecolor: '#404040',
        tickcolor: '#404040'
    }
};

// Export for use in templates
window.TrafficApp = {
    showNotification: showNotification,
    copyToClipboard: copyToClipboard,
    trafficColors: trafficColors,
    plotlyDarkTheme: plotlyDarkTheme,
    formatFileSize: formatFileSize
};

// Keyboard shortcuts
document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K for quick search (future enhancement)
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
        e.preventDefault();
        var searchInput = document.querySelector('input[type="search"]');
        if (searchInput) {
            searchInput.focus();
        }
    }
    
    // Escape to close modals
    if (e.key === 'Escape') {
        var modals = document.querySelectorAll('.modal.show');
        modals.forEach(function(modal) {
            var bsModal = bootstrap.Modal.getInstance(modal);
            if (bsModal) {
                bsModal.hide();
            }
        });
    }
});

// Performance monitoring (development only)
if (window.location.hostname === 'localhost' || window.location.hostname === '127.0.0.1') {
    window.addEventListener('load', function() {
        var loadTime = performance.timing.loadEventEnd - performance.timing.navigationStart;
        console.log('Page load time:', loadTime + 'ms');
    });
}
