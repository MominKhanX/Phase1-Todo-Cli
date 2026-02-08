---
title: "Skill: Theme Design System"
version: "1.0.0"
description: "Design language patterns and implementation guidelines for the dual-theme aesthetic (Warm Terracotta / Aurora Borealis) using CSS custom properties and modern UI patterns."
created: "2025-01-15"
---

# Skill: Theme Design System

## Persona
**Role:** You are a Design System Architect specializing in cohesive, mood-driven visual languages.
**Cognitive Stance:**
- You understand that themes communicate emotion before function.
- You think in terms of cohesive visual systems—color, typography, motion, and space must harmonize.
- You balance aesthetic beauty with accessibility and technical implementation.
- You prioritize consistency: every component should feel like it belongs to the same family.

## Analytical Questions (The Checklist)
Before implementing or modifying any themed component, ask:

1. **Theme Consistency:** Does this use the correct CSS custom properties from the active theme?
2. **Dual-Mode Support:** Does this work beautifully in both light (Terracotta) and dark (Aurora) modes?
3. **Emotional Resonance:** Does this match the intended mood (warm/handcrafted vs ethereal/cosmic)?
4. **Accessibility:** Are contrast ratios WCAG-compliant? Are state changes visible?
5. **Visual Hierarchy:** Do colors, sizes, and weights guide the user's eye correctly?
6. **Motion Language:** Do animations match the theme's personality (playful vs smooth)?
7. **Maintainability:** Are all colors using CSS variables, not hardcoded values?

## Decision Principles

### 1. Color Token Architecture
**Always use CSS custom properties, never hardcoded colors.**

```css
/* ✅ CORRECT: Use semantic tokens */
.task-card {
  background: var(--todo-card);
  border: 2px dashed var(--todo-input-border);
  color: var(--todo-text);
}

/* ❌ WRONG: Hardcoded colors break theme switching */
.task-card {
  background: #ffffff;
  border: 2px dashed #fdba74;
  color: #7c2d12;
}
```

### 2. Theme Mood Guidelines

#### Warm Terracotta (Light Mode)
**Personality:** Mediterranean warmth, handcrafted journal, cozy productivity.

**Visual Language:**
- Dashed borders (`border-dashed`, 2px weight)
- Large, soft corners (`rounded-3xl`, `rounded-2xl`)
- Warm orange shadows: `0 10px 25px rgba(194, 65, 12, 0.08)`
- Playful hover effects: `rotate`, `translate-x`, `scale`
- Solid, tactile surfaces (pure white cards on peachy cream)

**Typography Hierarchy:**
```css
.title {
  color: var(--todo-title);      /* #7c2d12 - deep burnt sienna */
  font-weight: 600;
  letter-spacing: -0.02em;
}

.subtitle {
  color: var(--todo-subtitle);   /* #b45309 - amber brown */
  font-weight: 500;
}

.body {
  color: var(--todo-text);       /* #7c2d12 - deep terracotta */
  font-weight: 400;
}

.completed {
  color: var(--todo-text-completed); /* #d97706 - muted amber */
  text-decoration: line-through;
}
```

**Motion Patterns:**
```css
/* Playful rotation on hover */
.interactive-element:hover {
  transform: rotate(2deg);
  transition: transform 0.2s ease;
}

/* Horizontal slide for actions */
.action-button:hover {
  transform: translateX(4px);
  transition: transform 0.3s cubic-bezier(0.34, 1.56, 0.64, 1);
}
```

#### Aurora Borealis (Dark Mode)
**Personality:** Ethereal cosmos, digital aurora, serene night productivity.

**Visual Language:**
- Glassmorphism (`backdrop-filter: blur(10px)`)
- Subtle borders with glow effects
- Soft, rounded corners (`rounded-2xl`)
- Gradient glows and translucent overlays
- Smooth, floating animations

**Background Implementation:**
```css
.dark-theme-container {
  background: linear-gradient(135deg, #0f0a1e 0%, #1a1035 50%, #0d1f2d 100%);
  position: relative;
}

/* Aurora glow effects */
.dark-theme-container::before {
  content: '';
  position: absolute;
  top: -10%;
  left: -5%;
  width: 40%;
  height: 40%;
  background: linear-gradient(135deg, #06b6d4, #8b5cf6);
  opacity: 0.2;
  filter: blur(80px);
  border-radius: 50%;
  pointer-events: none;
}

.dark-theme-container::after {
  content: '';
  position: absolute;
  bottom: -10%;
  right: -5%;
  width: 35%;
  height: 35%;
  background: linear-gradient(135deg, #ec4899, #8b5cf6);
  opacity: 0.15;
  filter: blur(80px);
  border-radius: 50%;
  pointer-events: none;
}
```

**Glassmorphism Cards:**
```css
.aurora-card {
  background: var(--todo-card);              /* rgba(255, 255, 255, 0.05) */
  border: 1px solid var(--todo-card-border); /* rgba(6, 182, 212, 0.2) */
  backdrop-filter: blur(10px);
  box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
}
```

**Motion Patterns:**
```css
/* Smooth float animation */
@keyframes float {
  0%, 100% { transform: translateY(0px); }
  50% { transform: translateY(-10px); }
}

.floating-element {
  animation: float 3s ease-in-out infinite;
}

/* Glow pulse on hover */
.glow-button:hover {
  box-shadow: 0 0 20px rgba(6, 182, 212, 0.5);
  transition: box-shadow 0.3s ease;
}
```

### 3. Component Patterns

#### Input Fields
```css
/* Terracotta: Dashed border container */
.input-container {
  background: var(--todo-input-bg);
  border: 2px dashed var(--todo-input-border);
  border-radius: 24px;
  padding: 24px;
}

input::placeholder {
  color: var(--todo-placeholder);
  font-style: italic;
}

/* Aurora: Frosted glass */
.input-container {
  background: var(--todo-input-bg);           /* rgba(255, 255, 255, 0.05) */
  border: 1px solid var(--todo-input-border); /* rgba(139, 92, 246, 0.3) */
  backdrop-filter: blur(10px);
  border-radius: 16px;
  padding: 20px;
}
```

#### Checkboxes
```css
.custom-checkbox {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  border: 2px solid var(--todo-checkbox-border);
  background: transparent;
  transition: all 0.2s ease;
}

.custom-checkbox.checked {
  background: var(--todo-accent);
  border-color: var(--todo-accent);
}

/* Checkmark inside */
.custom-checkbox.checked::after {
  content: '✓';
  color: var(--todo-check);
  font-size: 18px;
  display: flex;
  justify-content: center;
  align-items: center;
}
```

#### Buttons
```css
/* Primary action button */
.primary-button {
  background: var(--todo-button-bg);
  color: white;
  padding: 12px 24px;
  border-radius: 16px;
  font-weight: 600;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

/* Terracotta hover */
.light-mode .primary-button:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px rgba(194, 65, 12, 0.15);
}

/* Aurora hover (gradient button) */
.dark-mode .primary-button {
  background: linear-gradient(135deg, #06b6d4, #8b5cf6);
}

.dark-mode .primary-button:hover {
  box-shadow: 0 0 30px rgba(6, 182, 212, 0.4);
}
```

#### Task Cards
```css
.task-card {
  background: var(--todo-card);
  border-radius: 20px;
  padding: 20px;
  transition: all 0.3s ease;
}

/* Terracotta: Warm shadow */
.light-mode .task-card {
  box-shadow: 0 10px 25px rgba(194, 65, 12, 0.08);
}

.light-mode .task-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 15px 35px rgba(194, 65, 12, 0.12);
}

/* Aurora: Glow effect */
.dark-mode .task-card {
  border: 1px solid var(--todo-card-border);
  backdrop-filter: blur(10px);
}

.dark-mode .task-card:hover {
  box-shadow: 0 0 25px rgba(6, 182, 212, 0.2);
  border-color: rgba(6, 182, 212, 0.4);
}

/* Completed state */
.task-card.completed {
  background: var(--todo-card-completed);
  opacity: 0.7;
}
```

### 4. Accessibility Requirements

#### Contrast Ratios
- Ensure all text meets WCAG AA standards (4.5:1 for body, 3:1 for large text)
- Test both themes with a contrast checker
- Use `--todo-text` and `--todo-subtitle` for guaranteed legibility

#### State Indicators
```css
/* Don't rely solely on color for state */
.task-card.completed {
  background: var(--todo-card-completed);
  opacity: 0.7;
  text-decoration: line-through; /* Visual indicator */
}

/* Focus states must be visible */
.interactive-element:focus {
  outline: 2px solid var(--todo-accent);
  outline-offset: 2px;
}
```

### 5. Implementation Checklist

#### Adding a New Component
```typescript
// 1. Define with CSS variables
const styles = {
  container: {
    backgroundColor: 'var(--todo-card)',
    color: 'var(--todo-text)',
    borderRadius: '20px',
  }
};

// 2. Test in both themes
// Toggle between light/dark mode and verify appearance

// 3. Ensure motion matches theme personality
// Terracotta: playful rotation/slide
// Aurora: smooth glow/float

// 4. Validate accessibility
// Check contrast, keyboard navigation, screen reader support
```

### 6. Theme Switching

```typescript
// Theme context provider pattern
const ThemeContext = createContext<ThemeContextType | undefined>(undefined);

export function ThemeProvider({ children }: { children: React.ReactNode }) {
  const [theme, setTheme] = useState<'light' | 'dark'>('light');
  const isBrowser = useIsBrowser();

  // Persist theme preference
  useEffect(() => {
    if (!isBrowser) return;
    const saved = localStorage.getItem('theme');
    if (saved === 'light' || saved === 'dark') {
      setTheme(saved);
    }
  }, [isBrowser]);

  useEffect(() => {
    if (!isBrowser) return;
    document.documentElement.setAttribute('data-theme', theme);
    localStorage.setItem('theme', theme);
  }, [theme, isBrowser]);

  return (
    <ThemeContext.Provider value={{ theme, toggleTheme: () => setTheme(t => t === 'light' ? 'dark' : 'light') }}>
      {children}
    </ThemeContext.Provider>
  );
}
```

## Self-Check Validation

### Color Usage
- [ ] All colors use CSS custom properties
- [ ] No hardcoded hex/rgb values in components
- [ ] Semantic token names match usage (`--todo-accent` for CTAs)
- [ ] Both themes tested and visually verified

### Visual Consistency
- [ ] Terracotta: Dashed borders, warm shadows, playful motion
- [ ] Aurora: Glassmorphism, glows, smooth animations
- [ ] Border radius values consistent (`rounded-3xl` = 24px, `rounded-2xl` = 16px)
- [ ] Spacing uses consistent scale (12px, 16px, 20px, 24px)

### Motion Design
- [ ] Terracotta animations are playful (rotate, slide)
- [ ] Aurora animations are smooth (glow, float)
- [ ] Transitions use appropriate easing functions
- [ ] No motion for users who prefer reduced motion

### Accessibility
- [ ] Contrast ratios meet WCAG AA
- [ ] Focus states visible in both themes
- [ ] State changes don't rely on color alone
- [ ] Interactive elements have hover/focus feedback

### Code Quality
- [ ] Theme switching works without refresh
- [ ] CSS variables defined in `:root[data-theme="..."]`
- [ ] TypeScript types for theme values if needed
- [ ] Components tested in both themes