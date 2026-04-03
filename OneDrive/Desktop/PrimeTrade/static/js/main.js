/**
 * Main JavaScript for Trading Bot Dashboard
 */

// Check connection status
async function checkConnectionStatus() {
    try {
        const response = await fetch('/api/health');
        const data = await response.json();
        
        if (response.ok) {
            const statusBtn = document.querySelector('[id="connection-status"] button');
            if (statusBtn) {
                statusBtn.innerHTML = '<span class="w-1.5 h-1.5 bg-secondary rounded-full"></span><span id="status-text">CONNECTED</span>';
            }
            return true;
        }
    } catch (error) {
        console.error('Connection check failed:', error);
    }
    return false;
}

// Highlight current page in nav
function highlightCurrentNav() {
    const currentPath = window.location.pathname;
    document.querySelectorAll('.nav-link').forEach(link => {
        if (link.href.includes(currentPath.slice(1)) || (currentPath === '/' && link.href.endsWith('/'))) {
            link.classList.remove('text-[#4F4634]');
            link.classList.add('bg-[#272A2E]', 'text-[#F3BA2F]', 'rounded-xl');
        }
    });
}

// Format currency
function formatCurrency(value) {
    return new Intl.NumberFormat('en-US', {
        style: 'currency',
        currency: 'USD'
    }).format(value);
}

// Format percentage
function formatPercent(value) {
    const num = parseFloat(value);
    const sign = num >= 0 ? '+' : '';
    return `${sign}${num.toFixed(2)}%`;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    checkConnectionStatus();
    highlightCurrentNav();
});

// Check status every 30 seconds
setInterval(checkConnectionStatus, 30000);
