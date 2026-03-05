// ========================================
// GESTION DU MENU TOGGLE
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    const sidebar = document.querySelector('.sidebar');
    const menuToggle = document.querySelector('.menu-toggle');
    const mainContent = document.querySelector('.main-content');
    
    // Récupérer l'état du menu depuis localStorage
    const isSidebarCollapsed = localStorage.getItem('sidebarCollapsed') === 'true';
    
    // Appliquer l'état au chargement
    if (isSidebarCollapsed) {
        sidebar.classList.add('collapsed');
    }
    
    // Toggle du menu
    if (menuToggle) {
        menuToggle.addEventListener('click', function() {
            sidebar.classList.toggle('collapsed');
            
            // Sauvegarder l'état
            const isCollapsed = sidebar.classList.contains('collapsed');
            localStorage.setItem('sidebarCollapsed', isCollapsed);
            
            // Animation de l'icône
            const icon = this.querySelector('i');
            if (icon) {
                icon.style.transform = isCollapsed ? 'rotate(180deg)' : 'rotate(0deg)';
            }
        });
    }
    
    // Pour mobile - toggle complet
    if (window.innerWidth <= 1024) {
        if (menuToggle) {
            menuToggle.addEventListener('click', function(e) {
                e.stopPropagation();
                sidebar.classList.toggle('show');
            });
        }
        
        // Fermer le menu en cliquant ailleurs
        document.addEventListener('click', function(e) {
            if (!sidebar.contains(e.target) && !menuToggle.contains(e.target)) {
                sidebar.classList.remove('show');
            }
        });
    }
    
    // Activer le lien de menu actuel
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.navbar-menu a, .sidebar-menu a');
    navLinks.forEach(link => {
        if (link.getAttribute('href') === currentPath) {
            link.classList.add('active');
        }
    });
});

// ========================================
// GESTION DES ALERTES AVEC ANIMATION
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    const alerts = document.querySelectorAll('.alert');
    
    alerts.forEach((alert, index) => {
        // Animation d'entrée échelonnée
        setTimeout(() => {
            alert.style.animation = 'slideInDown 0.5s ease forwards';
        }, index * 100);
        
        // Auto-fermeture après 5 secondes
        setTimeout(() => {
            fadeOutAlert(alert);
        }, 5000);
        
        // Bouton de fermeture si présent
        const closeBtn = alert.querySelector('.alert-close');
        if (closeBtn) {
            closeBtn.addEventListener('click', () => fadeOutAlert(alert));
        }
    });
});

function fadeOutAlert(element) {
    element.style.animation = 'fadeOut 0.5s ease forwards';
    setTimeout(() => {
        element.remove();
    }, 500);
}

// ========================================
// GESTION DES MODALS AMÉLIORÉE
// ========================================

function openModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.classList.add('show');
        modal.style.animation = 'fadeIn 0.3s ease';
        document.body.style.overflow = 'hidden';
        
        // Focus sur le premier input
        const firstInput = modal.querySelector('input, textarea, select');
        if (firstInput) {
            setTimeout(() => firstInput.focus(), 100);
        }
    }
}

function closeModal(modalId) {
    const modal = document.getElementById(modalId);
    if (modal) {
        modal.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => {
            modal.classList.remove('show');
            document.body.style.overflow = 'auto';
        }, 300);
    }
}

// Fermer avec Escape
document.addEventListener('keydown', function(e) {
    if (e.key === 'Escape') {
        const modals = document.querySelectorAll('.modal.show');
        modals.forEach(modal => {
            closeModal(modal.id);
        });
    }
});

// Fermer en cliquant en dehors
window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        closeModal(event.target.id);
    }
};

// ========================================
// CONFIRMATION DE SUPPRESSION AMÉLIORÉE
// ========================================

function confirmDelete(event, itemName) {
    event.preventDefault();
    const form = event.target;
    
    // Créer une modal de confirmation custom
    const confirmModal = document.createElement('div');
    confirmModal.className = 'modal show';
    confirmModal.innerHTML = `
        <div class="modal-content" style="max-width: 400px; text-align: center;">
            <div style="font-size: 4rem; color: #ef4444; margin-bottom: 1rem;">
                <i class="fas fa-exclamation-triangle"></i>
            </div>
            <h2 style="color: #f1f5f9; margin-bottom: 1rem;">Confirmer la suppression</h2>
            <p style="color: #cbd5e1; margin-bottom: 2rem;">
                Êtes-vous sûr de vouloir supprimer <strong style="color: #6366f1;">"${itemName}"</strong> ?<br>
                Cette action est irréversible.
            </p>
            <div style="display: flex; gap: 1rem; justify-content: center;">
                <button onclick="this.closest('.modal').remove(); document.body.style.overflow = 'auto';" 
                        class="btn btn-secondary">
                    <i class="fas fa-times"></i> Annuler
                </button>
                <button onclick="document.querySelector('form[data-confirm]').submit();" 
                        class="btn btn-danger">
                    <i class="fas fa-trash"></i> Supprimer
                </button>
            </div>
        </div>
    `;
    
    form.setAttribute('data-confirm', 'true');
    document.body.appendChild(confirmModal);
    document.body.style.overflow = 'hidden';
    
    return false;
}

// ========================================
// RECHERCHE DANS LES TABLEAUX AMÉLIORÉE
// ========================================

function searchTable(inputId, tableId) {
    const input = document.getElementById(inputId);
    const filter = input.value.toUpperCase();
    const table = document.getElementById(tableId);
    const tr = table.getElementsByTagName('tr');
    let visibleCount = 0;

    for (let i = 1; i < tr.length; i++) {
        let found = false;
        const td = tr[i].getElementsByTagName('td');
        
        for (let j = 0; j < td.length; j++) {
            if (td[j]) {
                const txtValue = td[j].textContent || td[j].innerText;
                if (txtValue.toUpperCase().indexOf(filter) > -1) {
                    found = true;
                    break;
                }
            }
        }
        
        if (found) {
            tr[i].style.display = '';
            tr[i].style.animation = 'fadeIn 0.3s ease';
            visibleCount++;
        } else {
            tr[i].style.display = 'none';
        }
    }
    
    // Afficher un message si aucun résultat
    updateSearchMessage(table, visibleCount, filter);
}

function updateSearchMessage(table, count, filter) {
    let message = table.querySelector('.search-message');
    
    if (count === 0 && filter !== '') {
        if (!message) {
            message = document.createElement('tr');
            message.className = 'search-message';
            message.innerHTML = `
                <td colspan="100%" style="text-align: center; padding: 3rem; color: #94a3b8;">
                    <i class="fas fa-search" style="font-size: 3rem; opacity: 0.3; display: block; margin-bottom: 1rem;"></i>
                    Aucun résultat trouvé pour "${filter}"
                </td>
            `;
            table.querySelector('tbody').appendChild(message);
        }
    } else if (message) {
        message.remove();
    }
}

// ========================================
// VALIDATION DES FORMULAIRES AMÉLIORÉE
// ========================================

function validateForm(formId) {
    const form = document.getElementById(formId);
    const inputs = form.querySelectorAll('[required]');
    let isValid = true;
    let firstInvalid = null;

    inputs.forEach(input => {
        if (!input.value.trim()) {
            input.classList.add('error');
            isValid = false;
            if (!firstInvalid) firstInvalid = input;
            
            // Ajouter un message d'erreur
            showFieldError(input, 'Ce champ est requis');
        } else {
            input.classList.remove('error');
            removeFieldError(input);
        }
    });
    
    // Focus sur le premier champ invalide
    if (firstInvalid) {
        firstInvalid.focus();
        firstInvalid.scrollIntoView({ behavior: 'smooth', block: 'center' });
    }

    return isValid;
}

function showFieldError(input, message) {
    removeFieldError(input);
    const error = document.createElement('div');
    error.className = 'field-error';
    error.style.cssText = 'color: #ef4444; font-size: 0.875rem; margin-top: 0.5rem;';
    error.innerHTML = `<i class="fas fa-exclamation-circle"></i> ${message}`;
    input.parentElement.appendChild(error);
}

function removeFieldError(input) {
    const error = input.parentElement.querySelector('.field-error');
    if (error) error.remove();
}

// Retirer l'erreur quand l'utilisateur tape
document.addEventListener('DOMContentLoaded', function() {
    const inputs = document.querySelectorAll('.form-control');
    inputs.forEach(input => {
        input.addEventListener('input', function() {
            this.classList.remove('error');
            removeFieldError(this);
        });
    });
});

// ========================================
// NOTIFICATIONS TOAST MODERNES
// ========================================

function showNotification(message, type = 'info') {
    const notification = document.createElement('div');
    notification.className = `toast-notification toast-${type}`;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        z-index: 9999;
        min-width: 300px;
        padding: 1.25rem 1.5rem;
        background: linear-gradient(135deg, rgba(30, 41, 59, 0.98), rgba(15, 23, 42, 0.98));
        border: 1px solid;
        border-radius: 1rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.5);
        display: flex;
        align-items: center;
        gap: 1rem;
        animation: slideInRight 0.3s ease;
    `;
    
    const colors = {
        success: '#10b981',
        error: '#ef4444',
        warning: '#f59e0b',
        info: '#6366f1'
    };
    
    notification.style.borderColor = colors[type];
    
    const icons = {
        success: 'check-circle',
        error: 'times-circle',
        warning: 'exclamation-triangle',
        info: 'info-circle'
    };
    
    notification.innerHTML = `
        <i class="fas fa-${icons[type]}" style="font-size: 1.5rem; color: ${colors[type]};"></i>
        <span style="flex: 1; color: #f1f5f9; font-weight: 600;">${message}</span>
        <button onclick="this.parentElement.remove()" 
                style="background: none; border: none; color: #cbd5e1; cursor: pointer; font-size: 1.25rem;">
            <i class="fas fa-times"></i>
        </button>
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOutRight 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 4000);
}

// ========================================
// ANIMATIONS CSS SUPPLÉMENTAIRES
// ========================================

const style = document.createElement('style');
style.textContent = `
    @keyframes slideInRight {
        from { transform: translateX(400px); opacity: 0; }
        to { transform: translateX(0); opacity: 1; }
    }
    
    @keyframes slideOutRight {
        from { transform: translateX(0); opacity: 1; }
        to { transform: translateX(400px); opacity: 0; }
    }
    
    @keyframes fadeOut {
        from { opacity: 1; }
        to { opacity: 0; }
    }
    
    .form-control.error {
        border-color: #ef4444 !important;
        box-shadow: 0 0 0 4px rgba(239, 68, 68, 0.2) !important;
    }
`;
document.head.appendChild(style);

// ========================================
// FORMATAGE DES NOMBRES
// ========================================

function formatPrice(price) {
    return new Intl.NumberFormat('fr-FR', {
        style: 'currency',
        currency: 'MAD'
    }).format(price);
}

function formatNumber(number) {
    return new Intl.NumberFormat('fr-FR').format(number);
}

// ========================================
// COPIER DANS LE PRESSE-PAPIERS
// ========================================

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showNotification('Copié dans le presse-papiers !', 'success');
    }).catch(err => {
        console.error('Erreur lors de la copie:', err);
        showNotification('Erreur lors de la copie', 'error');
    });
}

// ========================================
// LOADING SPINNER
// ========================================

function showLoading() {
    const loader = document.createElement('div');
    loader.id = 'loading-overlay';
    loader.style.cssText = `
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(15, 23, 42, 0.95);
        display: flex;
        justify-content: center;
        align-items: center;
        z-index: 9999;
        backdrop-filter: blur(5px);
    `;
    loader.innerHTML = `
        <div style="text-align: center;">
            <div style="width: 60px; height: 60px; border: 4px solid rgba(99, 102, 241, 0.2); 
                        border-top-color: #6366f1; border-radius: 50%; 
                        animation: spin 1s linear infinite; margin: 0 auto 1rem;"></div>
            <p style="color: #cbd5e1; font-weight: 600;">Chargement...</p>
        </div>
    `;
    
    const spinStyle = document.createElement('style');
    spinStyle.textContent = `
        @keyframes spin {
            to { transform: rotate(360deg); }
        }
    `;
    document.head.appendChild(spinStyle);
    
    document.body.appendChild(loader);
}

function hideLoading() {
    const loader = document.getElementById('loading-overlay');
    if (loader) {
        loader.style.animation = 'fadeOut 0.3s ease';
        setTimeout(() => loader.remove(), 300);
    }
}

// ========================================
// RACCOURCIS CLAVIER
// ========================================

document.addEventListener('keydown', function(e) {
    // Ctrl + S pour sauvegarder
    if (e.ctrlKey && e.key === 's') {
        e.preventDefault();
        const form = document.querySelector('form');
        if (form) {
            showNotification('Sauvegarde en cours...', 'info');
            form.submit();
        }
    }
    
    // Ctrl + K pour focus sur la recherche
    if (e.ctrlKey && e.key === 'k') {
        e.preventDefault();
        const searchInput = document.querySelector('#searchInput, input[type="search"]');
        if (searchInput) searchInput.focus();
    }
});

// ========================================
// INITIALISATION FINALE
// ========================================

console.log('%c🚀 Application de Gestion de Stock - Moderne ✨', 
    'color: #6366f1; font-size: 16px; font-weight: bold; padding: 10px;');
console.log('%cVersion: 2.0 | Design: Modern Dark Theme', 
    'color: #8b5cf6; font-size: 12px;');





    // ========================================
// GESTION DU MENU TOGGLE
// Ajouter ce code dans main.js
// ========================================

document.addEventListener('DOMContentLoaded', function() {
    // Éléments du DOM
    const menuToggle = document.querySelector('.menu-toggle');
    const sidebar = document.querySelector('.sidebar');
    const sidebarClose = document.querySelector('.sidebar-close');
    const sidebarOverlay = document.querySelector('.sidebar-overlay');
    const toggleSidebarBtn = document.querySelector('.toggle-sidebar-btn');

    // Fonction pour ouvrir la sidebar
    function openSidebar() {
        sidebar.classList.add('active');
        if (sidebarOverlay) {
            sidebarOverlay.classList.add('active');
        }
        document.body.style.overflow = 'hidden'; // Empêcher le scroll
    }

    // Fonction pour fermer la sidebar
    function closeSidebar() {
        sidebar.classList.remove('active');
        if (sidebarOverlay) {
            sidebarOverlay.classList.remove('active');
        }
        document.body.style.overflow = 'auto'; // Réactiver le scroll
    }

    // Fonction pour toggle la sidebar (desktop)
    function toggleSidebarCollapse() {
        sidebar.classList.toggle('collapsed');
        // Sauvegarder l'état dans localStorage
        const isCollapsed = sidebar.classList.contains('collapsed');
        localStorage.setItem('sidebarCollapsed', isCollapsed);
    }

    // Event listeners
    if (menuToggle) {
        menuToggle.addEventListener('click', openSidebar);
    }

    if (sidebarClose) {
        sidebarClose.addEventListener('click', closeSidebar);
    }

    if (sidebarOverlay) {
        sidebarOverlay.addEventListener('click', closeSidebar);
    }

    if (toggleSidebarBtn) {
        toggleSidebarBtn.addEventListener('click', toggleSidebarCollapse);
    }

    // Fermer la sidebar avec la touche Échap
    document.addEventListener('keydown', function(e) {
        if (e.key === 'Escape' && sidebar.classList.contains('active')) {
            closeSidebar();
        }
    });

    // Fermer la sidebar au clic sur un lien (mobile)
    const sidebarLinks = sidebar.querySelectorAll('.sidebar-menu a');
    sidebarLinks.forEach(link => {
        link.addEventListener('click', function() {
            if (window.innerWidth <= 768) {
                closeSidebar();
            }
        });
    });

    // Restaurer l'état de la sidebar au chargement (desktop)
    if (window.innerWidth > 768) {
        const isCollapsed = localStorage.getItem('sidebarCollapsed') === 'true';
        if (isCollapsed) {
            sidebar.classList.add('collapsed');
        }
    }

    // Gérer le redimensionnement de la fenêtre
    let resizeTimer;
    window.addEventListener('resize', function() {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(function() {
            if (window.innerWidth > 768) {
                // En mode desktop, retirer les classes mobile
                sidebar.classList.remove('active');
                if (sidebarOverlay) {
                    sidebarOverlay.classList.remove('active');
                }
                document.body.style.overflow = 'auto';
            } else {
                // En mode mobile, retirer la classe collapsed
                sidebar.classList.remove('collapsed');
            }
        }, 250);
    });

    console.log('Menu Toggle initialisé ✓');
});