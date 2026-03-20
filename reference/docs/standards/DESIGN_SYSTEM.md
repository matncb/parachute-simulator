# Design System - Pescaria App

**Version**: 2.0  
**Last Updated**: February 13, 2026  
**Status**: ✅ Active - MANDATORY for all UI development

**Figma**: [TBD - Link to design files]  
**Storybook**: [TBD - Component library]

---

## 1. Design Philosophy

### 1.1 Core Principles

1. **Dark-First**: Modern dark theme as default (sleek, technological, less eye strain), with light theme option
2. **Brazilian-First**: Design reflects Brazilian fishing culture, aquatic colors, local imagery
3. **Technological**: Contemporary tech aesthetic with subtle gradients, glass morphism effects
4. **Accessibility**: WCAG 2.1 AA compliance, support for screen readers, high contrast modes
5. **Trust**: Professional, credible design that builds confidence in fraud validation
6. **Mobile-First**: 90% of users on mobile, design for touch, optimize for small screens

### 1.2 Target Devices

**Mobile**:
- iOS 14+ (iPhone 8 and newer: 375x667 to 428x926)
- Android 10+ (360x640 to 412x915)
- Support for tablets (768x1024 and up)

**Web** (future):
- Desktop: 1280x720 minimum
- Responsive breakpoints: 360px, 768px, 1024px, 1440px

---

## 2. Color Palette

### 2.1 Dark Theme Colors (DEFAULT)

**Brand Identity**: Deep waters, night fishing, technological modern aesthetic

```dart
// lib/shared/theme/app_colors_dark.dart

class AppColorsDark {
  // Background (dark base)
  static const Color background = Color(0xFF0A0E27);        // Deep navy blue (almost black)
  static const Color surface = Color(0xFF151B3D);           // Card/surface background
  static const Color surfaceVariant = Color(0xFF1E2749);    // Elevated surfaces
  
  // Primary - Cyan/Aqua (água profunda tecnológica)
  static const Color primary = Color(0xFF00D9FF);           // Electric cyan
  static const Color primaryLight = Color(0xFF4DFFFF);
  static const Color primaryDark = Color(0xFF00A3CC);
  
  // Secondary - Electric Purple (tecnológico, moderno)
  static const Color secondary = Color(0xFF8B5CF6);         // Vibrant purple
  static const Color secondaryLight = Color(0xFFA78BFA);
  static const Color secondaryDark = Color(0xFF7C3AED);
  
  // Accent - Neon Green (destaque, validação)
  static const Color accent = Color(0xFF10B981);            // Emerald green
  static const Color accentLight = Color(0xFF34D399);
  static const Color accentDark = Color(0xFF059669);
  
  // Gradient overlays (glass morphism, cards)
  static const Color gradientStart = Color(0xFF0A0E27);
  static const Color gradientEnd = Color(0xFF1E2749);
  
  // Glass morphism (semi-transparent overlays)
  static const Color glassOverlay = Color(0x1AFFFFFF);      // 10% white overlay
  static const Color glassStroke = Color(0x33FFFFFF);       // 20% white border
}
```

### 2.2 Dark Theme Text & Neutral Colors

```dart
class AppColorsDark {
  // Text colors (light on dark)
  static const Color textPrimary = Color(0xFFFFFFFF);       // White text
  static const Color textSecondary = Color(0xFFB4B8D4);     // Muted blue-gray
  static const Color textTertiary = Color(0xFF6B7095);      // Dimmer text
  static const Color textDisabled = Color(0xFF3D4466);      // Disabled state
  
  // Borders & dividers
  static const Color border = Color(0xFF2A3150);            // Subtle borders
  static const Color borderLight = Color(0xFF1E2545);       // Lighter borders
  static const Color divider = Color(0xFF1A1F3A);           // Dividers
  
  // Overlays & shadows
  static const Color overlay = Color(0x80000000);           // 50% black overlay (modals)
  static const Color shadow = Color(0x40000000);            // 25% black shadow
}
```

### 2.3 Dark Theme Semantic Colors

```dart
class AppColorsDark {
  // Success (validated catch, successful booking)
  static const Color success = Color(0xFF10B981);           // Emerald green
  static const Color successBg = Color(0xFF064E3B);         // Dark green background
  static const Color successBorder = Color(0xFF059669);     // Green border
  
  // Warning (pending validation, fraud score 30-70)
  static const Color warning = Color(0xFFFBBF24);           // Amber yellow
  static const Color warningBg = Color(0xFF78350F);         // Dark amber background
  static const Color warningBorder = Color(0xFFF59E0B);     // Amber border
  
  // Error (rejected catch, fraud detected, API error)
  static const Color error = Color(0xFFEF4444);             // Red
  static const Color errorBg = Color(0xFF7F1D1D);           // Dark red background
  static const Color errorBorder = Color(0xFFDC2626);       // Red border
  
  // Info (notifications, tips)
  static const Color info = Color(0xFF3B82F6);              // Blue
  static const Color infoBg = Color(0xFF1E3A8A);            // Dark blue background
  static const Color infoBorder = Color(0xFF2563EB);        // Blue border
}
```

### 2.4 Dark Theme Validation Status Colors

```dart
class AppColorsDark {
  // Catch validation statuses (vibrant on dark)
  static const Color validatedGreen = Color(0xFF10B981);   // ✅ Validated (emerald)
  static const Color verifiedCyan = Color(0xFF00D9FF);     // ✓ Verified (electric cyan)
  static const Color competitionGold = Color(0xFFFBBF24);  // 🏆 Competition-Certified (amber gold)
  static const Color pendingPurple = Color(0xFF8B5CF6);    // ⏳ Pending (purple)
  static const Color rejectedRed = Color(0xFFEF4444);      // ❌ Rejected (red)
}
```

### 2.5 Light Theme Colors (OPTIONAL - User Toggle)

**Note**: Light theme available for users who prefer it, but dark is default.

```dart
// lib/shared/theme/app_colors_light.dart

class AppColorsLight {
  // Background (light base)
  static const Color background = Color(0xFFF8FAFC);        // Light gray-blue
  static const Color surface = Color(0xFFFFFFFF);           // White cards
  static const Color surfaceVariant = Color(0xFFF1F5F9);    // Light gray
  
  // Primary - Deep Blue (água tropical clara)
  static const Color primary = Color(0xFF0077BE);           // Tropical blue
  static const Color primaryLight = Color(0xFF4A9ED8);
  static const Color primaryDark = Color(0xFF005A94);
  
  // Secondary - Sunset Orange
  static const Color secondary = Color(0xFFFF6B35);         // Orange
  static const Color secondaryLight = Color(0xFFFF8F5C);
  static const Color secondaryDark = Color(0xFFE55A2B);
  
  // Accent - Nature Green
  static const Color accent = Color(0xFF28A745);            // Green
  static const Color accentLight = Color(0xFF5CB85C);
  static const Color accentDark = Color(0xFF1E7E34);
  
  // Text colors (dark on light)
  static const Color textPrimary = Color(0xFF1E293B);       // Dark slate
  static const Color textSecondary = Color(0xFF64748B);     // Gray
  static const Color textTertiary = Color(0xFF94A3B8);      // Light gray
  static const Color textDisabled = Color(0xFFCBD5E1);      // Very light gray
  
  // Borders & dividers
  static const Color border = Color(0xFFE2E8F0);            // Light border
  static const Color divider = Color(0xFFF1F5F9);           // Very light divider
  
  // Semantic colors (same as dark theme with adjusted backgrounds)
  static const Color success = Color(0xFF10B981);
  static const Color successBg = Color(0xFFD1FAE5);
  static const Color warning = Color(0xFFF59E0B);
  static const Color warningBg = Color(0xFFFEF3C7);
  static const Color error = Color(0xFFEF4444);
  static const Color errorBg = Color(0xFFFEE2E2);
  static const Color info = Color(0xFF3B82F6);
  static const Color infoBg = Color(0xFFDCEEFB);
}
```

---

## 3. Typography

### 3.1 Font Family

**Primary Font**: **Inter** (Google Fonts)
- Clean, modern, excellent readability on mobile
- Supports Portuguese special characters (á, ç, õ, etc.)
- Variable font weights (300, 400, 500, 600, 700)

**Fallback**: System fonts (San Francisco iOS, Roboto Android)

```yaml
# pubspec.yaml
dependencies:
  google_fonts: ^6.1.0

# Usage in Flutter
import 'package:google_fonts/google_fonts.dart';

final textTheme = GoogleFonts.interTextTheme();
```

### 3.2 Type Scale

```dart
// lib/shared/theme/app_text_styles.dart

class AppTextStyles {
  // Headings
  static TextStyle h1 = GoogleFonts.inter(
    fontSize: 32,
    fontWeight: FontWeight.w700, // Bold
    height: 1.25,
    letterSpacing: -0.5,
    color: AppColors.gray900,
  );
  
  static TextStyle h2 = GoogleFonts.inter(
    fontSize: 28,
    fontWeight: FontWeight.w700,
    height: 1.3,
    letterSpacing: -0.3,
    color: AppColors.gray900,
  );
  
  static TextStyle h3 = GoogleFonts.inter(
    fontSize: 24,
    fontWeight: FontWeight.w600, // Semibold
    height: 1.35,
    letterSpacing: -0.2,
    color: AppColors.gray900,
  );
  
  static TextStyle h4 = GoogleFonts.inter(
    fontSize: 20,
    fontWeight: FontWeight.w600,
    height: 1.4,
    color: AppColors.gray900,
  );
  
  // Body text
  static TextStyle bodyLarge = GoogleFonts.inter(
    fontSize: 16,
    fontWeight: FontWeight.w400, // Regular
    height: 1.5,
    color: AppColors.gray700,
  );
  
  static TextStyle bodyMedium = GoogleFonts.inter(
    fontSize: 14,
    fontWeight: FontWeight.w400,
    height: 1.5,
    color: AppColors.gray700,
  );
  
  static TextStyle bodySmall = GoogleFonts.inter(
    fontSize: 12,
    fontWeight: FontWeight.w400,
    height: 1.5,
    color: AppColors.gray600,
  );
  
  // Labels (buttons, form labels)
  static TextStyle labelLarge = GoogleFonts.inter(
    fontSize: 16,
    fontWeight: FontWeight.w600,
    height: 1.25,
    color: AppColors.gray900,
  );
  
  static TextStyle labelMedium = GoogleFonts.inter(
    fontSize: 14,
    fontWeight: FontWeight.w500, // Medium
    height: 1.25,
    color: AppColors.gray900,
  );
  
  static TextStyle labelSmall = GoogleFonts.inter(
    fontSize: 12,
    fontWeight: FontWeight.w500,
    height: 1.25,
    letterSpacing: 0.5,
    color: AppColors.gray700,
  );
  
  // Captions (timestamps, metadata)
  static TextStyle caption = GoogleFonts.inter(
    fontSize: 12,
    fontWeight: FontWeight.w400,
    height: 1.33,
    color: AppColors.gray500,
  );
  
  // Overline (categories, tags)
  static TextStyle overline = GoogleFonts.inter(
    fontSize: 10,
    fontWeight: FontWeight.w600,
    height: 1.6,
    letterSpacing: 1.5,
    color: AppColors.gray500,
  );
}
```

### 3.3 Text Usage Guidelines

| Element | Style | Usage |
|---------|-------|-------|
| **Screen Title** | H2 | "My Catches", "Pesqueiro Map" |
| **Card Title** | H4 | Catch card fish species, pesqueiro name |
| **Button Text** | Label Medium | Primary/secondary buttons |
| **Body Content** | Body Medium | Post captions, descriptions, reviews |
| **Form Labels** | Label Small | Input field labels |
| **Timestamp** | Caption | "2 hours ago", "Published on 01/02/2026" |
| **Tag/Badge** | Overline | "VERIFIED", "PREMIUM", "NEW" |

---

## 4. Spacing & Layout

### 4.1 Spacing Scale (8pt Grid)

```dart
class AppSpacing {
  static const double xs = 4.0;    // Extra small: icon padding
  static const double sm = 8.0;    // Small: tight spacing
  static const double md = 16.0;   // Medium: default spacing
  static const double lg = 24.0;   // Large: section spacing
  static const double xl = 32.0;   // Extra large: major sections
  static const double xxl = 48.0;  // Extra extra large: screen padding
}
```

**Usage**:
- **4px**: Icon padding, chip spacing
- **8px**: Between related elements (icon + text)
- **16px**: Default padding/margin, between form fields
- **24px**: Between card sections, screen edge padding
- **32px**: Between major sections (feed posts)
- **48px**: Top/bottom screen padding, empty states

### 4.2 Border Radius

```dart
class AppBorderRadius {
  static const double sm = 4.0;    // Small: tags, badges
  static const double md = 8.0;    // Medium: buttons, inputs
  static const double lg = 12.0;   // Large: cards, modals
  static const double xl = 16.0;   // Extra large: images, avatars
  static const double round = 100.0; // Circular: profile photos
}
```

### 4.3 Elevation & Shadows

```dart
class AppElevation {
  // Material Design elevation levels
  static const List<BoxShadow> level1 = [
    BoxShadow(
      color: Color(0x0D000000), // 5% black
      offset: Offset(0, 1),
      blurRadius: 2,
      spreadRadius: 0,
    ),
  ];
  
  static const List<BoxShadow> level2 = [
    BoxShadow(
      color: Color(0x1A000000), // 10% black
      offset: Offset(0, 2),
      blurRadius: 4,
      spreadRadius: 0,
    ),
  ];
  
  static const List<BoxShadow> level3 = [
    BoxShadow(
      color: Color(0x26000000), // 15% black
      offset: Offset(0, 4),
      blurRadius: 8,
      spreadRadius: 0,
    ),
  ];
  
  static const List<BoxShadow> level4 = [
    BoxShadow(
      color: Color(0x33000000), // 20% black
      offset: Offset(0, 8),
      blurRadius: 16,
      spreadRadius: 0,
    ),
  ];
}

// Usage guidelines
// Level 1: Buttons, chips
// Level 2: Cards (default)
// Level 3: Floating action button, app bar (scrolled)
// Level 4: Modal dialogs, bottom sheets
```

---

## 5. Components

### 5.1 Buttons

#### Primary Button

```dart
class PrimaryButton extends StatelessWidget {
  final String text;
  final VoidCallback? onPressed;
  final bool isLoading;
  
  const PrimaryButton({
    Key? key,
    required this.text,
    this.onPressed,
    this.isLoading = false,
  }) : super(key: key);
  
  @override
  Widget build(BuildContext context) {
    return ElevatedButton(
      onPressed: isLoading ? null : onPressed,
      style: ElevatedButton.styleFrom(
        backgroundColor: AppColors.primaryBlue,
        foregroundColor: AppColors.white,
        padding: const EdgeInsets.symmetric(
          horizontal: AppSpacing.lg,
          vertical: AppSpacing.md,
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppBorderRadius.md),
        ),
        elevation: 2,
        minimumSize: const Size(double.infinity, 48), // Full width, 48px height
      ),
      child: isLoading
          ? const SizedBox(
              width: 20,
              height: 20,
              child: CircularProgressIndicator(
                strokeWidth: 2,
                valueColor: AlwaysStoppedAnimation<Color>(AppColors.white),
              ),
            )
          : Text(
              text,
              style: AppTextStyles.labelMedium.copyWith(
                color: AppColors.white,
              ),
            ),
    );
  }
}

// Usage
// ✅ CORRECT: Use i18n
PrimaryButton(
  text: 'catch.create_button'.tr(), // Translated to "Criar Captura" in pt-BR
  onPressed: () { /* ... */ },
  isLoading: state is Loading,
)

// ❌ WRONG: Hardcoded Portuguese
// PrimaryButton(
//   text: 'Criar Captura',
//   onPressed: () { /* ... */ },
// )
```

#### Secondary Button

```dart
class SecondaryButton extends StatelessWidget {
  final String text;
  final VoidCallback? onPressed;
  
  @override
  Widget build(BuildContext context) {
    return OutlinedButton(
      onPressed: onPressed,
      style: OutlinedButton.styleFrom(
        foregroundColor: AppColors.primaryBlue,
        side: const BorderSide(color: AppColors.primaryBlue, width: 1.5),
        padding: const EdgeInsets.symmetric(
          horizontal: AppSpacing.lg,
          vertical: AppSpacing.md,
        ),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(AppBorderRadius.md),
        ),
        minimumSize: const Size(double.infinity, 48),
      ),
      child: Text(
        text,
        style: AppTextStyles.labelMedium.copyWith(
          color: AppColors.primaryBlue,
        ),
      ),
    );
  }
}
```

#### Text Button (Tertiary)

```dart
class TertiaryButton extends StatelessWidget {
  final String text;
  final VoidCallback? onPressed;
  
  @override
  Widget build(BuildContext context) {
    return TextButton(
      onPressed: onPressed,
      style: TextButton.styleFrom(
        foregroundColor: AppColors.primaryBlue,
        padding: const EdgeInsets.symmetric(
          horizontal: AppSpacing.md,
          vertical: AppSpacing.sm,
        ),
      ),
      child: Text(
        text,
        style: AppTextStyles.labelMedium.copyWith(
          color: AppColors.primaryBlue,
        ),
      ),
    );
  }
}
```

### 5.2 Form Inputs

#### Text Input

```dart
class AppTextField extends StatelessWidget {
  final String label;
  final String? hintText;
  final TextEditingController? controller;
  final String? errorText;
  final bool obscureText;
  final TextInputType keyboardType;
  final int? maxLines;
  
  @override
  Widget build(BuildContext context) {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Text(label, style: AppTextStyles.labelSmall),
        const SizedBox(height: AppSpacing.xs),
        TextField(
          controller: controller,
          obscureText: obscureText,
          keyboardType: keyboardType,
          maxLines: maxLines ?? 1,
          style: AppTextStyles.bodyMedium,
          decoration: InputDecoration(
            hintText: hintText,
            hintStyle: AppTextStyles.bodyMedium.copyWith(
              color: AppColors.gray500,
            ),
            errorText: errorText,
            filled: true,
            fillColor: AppColors.gray100,
            border: OutlineInputBorder(
              borderRadius: BorderRadius.circular(AppBorderRadius.md),
              borderSide: BorderSide(color: AppColors.gray300),
            ),
            enabledBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(AppBorderRadius.md),
              borderSide: BorderSide(color: AppColors.gray300),
            ),
            focusedBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(AppBorderRadius.md),
              borderSide: BorderSide(color: AppColors.primaryBlue, width: 2),
            ),
            errorBorder: OutlineInputBorder(
              borderRadius: BorderRadius.circular(AppBorderRadius.md),
              borderSide: BorderSide(color: AppColors.error, width: 1.5),
            ),
            contentPadding: const EdgeInsets.all(AppSpacing.md),
          ),
        ),
      ],
    );
  }
}
```

### 5.3 Cards

#### Catch Card (Feed)

```dart
class CatchCard extends StatelessWidget {
  final Catch catch_;
  
  @override
  Widget build(BuildContext context) {
    return Card(
      margin: const EdgeInsets.symmetric(
        horizontal: AppSpacing.md,
        vertical: AppSpacing.sm,
      ),
      shape: RoundedRectangleBorder(
        borderRadius: BorderRadius.circular(AppBorderRadius.lg),
      ),
      elevation: 2,
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          // User header
          Padding(
            padding: const EdgeInsets.all(AppSpacing.md),
            child: Row(
              children: [
                CircleAvatar(
                  radius: 20,
                  backgroundImage: NetworkImage(catch_.user.photoUrl),
                ),
                const SizedBox(width: AppSpacing.sm),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        catch_.user.name,
                        style: AppTextStyles.labelMedium,
                      ),
                      Text(
                        formatTimeAgo(catch_.createdAt),
                        style: AppTextStyles.caption,
                      ),
                    ],
                  ),
                ),
                // Validation badge
                ValidationBadge(status: catch_.validationStatus),
              ],
            ),
          ),
          
          // Photo
          AspectRatio(
            aspectRatio: 4 / 3,
            child: Image.network(
              catch_.photoUrls.first,
              fit: BoxFit.cover,
            ),
          ),
          
          // Content
          Padding(
            padding: const EdgeInsets.all(AppSpacing.md),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  catch_.fishSpecies.commonName,
                  style: AppTextStyles.h4,
                ),
                const SizedBox(height: AppSpacing.xs),
                Row(
                  children: [
                    Icon(Icons.scale, size: 16, color: AppColors.gray600),
                    const SizedBox(width: AppSpacing.xs),
                    Text(
                      '${catch_.weightGrams / 1000} kg',
                      style: AppTextStyles.bodyMedium,
                    ),
                    if (catch_.lengthCm != null) ...[
                      const SizedBox(width: AppSpacing.md),
                      Icon(Icons.straighten, size: 16, color: AppColors.gray600),
                      const SizedBox(width: AppSpacing.xs),
                      Text(
                        '${catch_.lengthCm} cm',
                        style: AppTextStyles.bodyMedium,
                      ),
                    ],
                  ],
                ),
                if (catch_.caption != null) ...[
                  const SizedBox(height: AppSpacing.sm),
                  Text(
                    catch_.caption!,
                    style: AppTextStyles.bodyMedium,
                    maxLines: 3,
                    overflow: TextOverflow.ellipsis,
                  ),
                ],
              ],
            ),
          ),
          
          // Actions (like, comment, share)
          const Divider(height: 1),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: AppSpacing.xs),
            child: Row(
              children: [
                IconButton(
                  icon: Icon(
                    catch_.isLiked ? Icons.favorite : Icons.favorite_border,
                    color: catch_.isLiked ? AppColors.error : AppColors.gray600,
                  ),
                  onPressed: () { /* ... */ },
                ),
                Text('${catch_.likesCount}', style: AppTextStyles.bodySmall),
                const SizedBox(width: AppSpacing.md),
                IconButton(
                  icon: Icon(Icons.comment_outlined, color: AppColors.gray600),
                  onPressed: () { /* ... */ },
                ),
                Text('${catch_.commentsCount}', style: AppTextStyles.bodySmall),
                const Spacer(),
                IconButton(
                  icon: Icon(Icons.share_outlined, color: AppColors.gray600),
                  onPressed: () { /* ... */ },
                ),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
```

### 5.4 Badges & Tags

#### Validation Badge

```dart
class ValidationBadge extends StatelessWidget {
  final ValidationStatus status;
  
  @override
  Widget build(BuildContext context) {
    final config = _getConfig(status);
    
    return Container(
      padding: const EdgeInsets.symmetric(
        horizontal: AppSpacing.sm,
        vertical: AppSpacing.xs,
      ),
      decoration: BoxDecoration(
        color: config.backgroundColor,
        borderRadius: BorderRadius.circular(AppBorderRadius.sm),
      ),
      child: Row(
        mainAxisSize: MainAxisSize.min,
        children: [
          Icon(config.icon, size: 14, color: config.color),
          const SizedBox(width: AppSpacing.xs),
          Text(
            config.label,
            style: AppTextStyles.overline.copyWith(color: config.color),
          ),
        ],
      ),
    );
  }
  
  _BadgeConfig _getConfig(ValidationStatus status) {
    switch (status) {
      case ValidationStatus.validated:
        return _BadgeConfig(
          label: 'VALIDADO',
          icon: Icons.check_circle,
          color: AppColors.validatedGreen,
          backgroundColor: AppColors.successLight,
        );
      case ValidationStatus.verified:
        return _BadgeConfig(
          label: 'VERIFICADO',
          icon: Icons.verified,
          color: AppColors.verifiedBlue,
          backgroundColor: AppColors.infoLight,
        );
      case ValidationStatus.competitionCertified:
        return _BadgeConfig(
          label: 'CERTIFICADO',
          icon: Icons.emoji_events,
          color: AppColors.competitionGold,
          backgroundColor: Color(0xFFFFF9E6),
        );
      case ValidationStatus.pending:
        return _BadgeConfig(
          label: 'PENDENTE',
          icon: Icons.hourglass_empty,
          color: AppColors.pendingYellow,
          backgroundColor: AppColors.warningLight,
        );
      case ValidationStatus.rejected:
        return _BadgeConfig(
          label: 'REJEITADO',
          icon: Icons.cancel,
          color: AppColors.rejectedRed,
          backgroundColor: AppColors.errorLight,
        );
    }
  }
}

class _BadgeConfig {
  final String label;
  final IconData icon;
  final Color color;
  final Color backgroundColor;
  
  _BadgeConfig({
    required this.label,
    required this.icon,
    required this.color,
    required this.backgroundColor,
  });
}
```

---

## 6. Icons

### 6.1 Icon Library

**Primary**: Material Icons (built into Flutter)  
**Custom**: SVG icons for fishing-specific elements

```dart
class AppIcons {
  // Navigation
  static const IconData home = Icons.home;
  static const IconData map = Icons.map;
  static const IconData add = Icons.add_circle;
  static const IconData notifications = Icons.notifications;
  static const IconData profile = Icons.person;
  
  // Catch-related
  static const IconData catch_ = Icons.phishing; // Fishing rod icon
  static const IconData weight = Icons.scale;
  static const IconData length = Icons.straighten;
  static const IconData camera = Icons.camera_alt;
  static const IconData photo = Icons.photo_library;
  static const IconData video = Icons.videocam;
  
  // Validation
  static const IconData validated = Icons.check_circle;
  static const IconData verified = Icons.verified;
  static const IconData competition = Icons.emoji_events;
  static const IconData warning = Icons.warning;
  static const IconData error = Icons.cancel;
  
  // Social
  static const IconData like = Icons.favorite;
  static const IconData comment = Icons.comment;
  static const IconData share = Icons.share;
  static const IconData follow = Icons.person_add;
  
  // Booking
  static const IconData calendar = Icons.calendar_today;
  static const IconData time = Icons.schedule;
  static const IconData location = Icons.location_on;
  static const IconData payment = Icons.payment;
  
  // Settings
  static const IconData settings = Icons.settings;
  static const IconData logout = Icons.logout;
  static const IconData help = Icons.help;
}
```

### 6.2 Icon Sizes

```dart
class AppIconSizes {
  static const double xs = 16.0;   // Small icons in text
  static const double sm = 20.0;   // Navigation bar
  static const double md = 24.0;   // Default icon size
  static const double lg = 32.0;   // Header icons
  static const double xl = 48.0;   // Empty state icons
  static const double xxl = 64.0;  // Large illustrations
}
```

---

## 7. Imagery

### 7.1 Photo Guidelines

**Catch Photos**:
- Aspect ratio: 4:3 (ideal for mobile viewing)
- Minimum resolution: 1200x900px
- Maximum file size: 10MB per photo
- Format: JPEG (optimized), WebP (future)
- Compression: Cloudinary auto-optimization

**Pesqueiro Photos**:
- Cover photo: 16:9 aspect ratio (1920x1080)
- Gallery photos: 4:3 aspect ratio
- High quality (professional if possible)

### 7.2 Avatar Guidelines

- Size: 200x200px minimum
- Shape: Circular crop
- Format: JPEG or PNG
- Max file size: 2MB

### 7.3 Placeholders

```dart
class AppPlaceholders {
  // User avatar placeholder
  static Widget avatarPlaceholder({double size = 40}) {
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        color: AppColors.gray300,
        shape: BoxShape.circle,
      ),
      child: Icon(
        Icons.person,
        size: size * 0.6,
        color: AppColors.gray500,
      ),
    );
  }
  
  // Catch photo placeholder (while loading)
  static Widget photoPlaceholder({double? width, double? height}) {
    return Container(
      width: width,
      height: height,
      color: AppColors.gray200,
      child: const Center(
        child: Icon(
          Icons.image,
          size: 48,
          color: AppColors.gray400,
        ),
      ),
    );
  }
}
```

---

## 8. Animations

### 8.1 Duration Standards

```dart
class AppAnimations {
  // Duration
  static const Duration instant = Duration(milliseconds: 100);   // Micro-interactions
  static const Duration fast = Duration(milliseconds: 200);      // Buttons, toggles
  static const Duration normal = Duration(milliseconds: 300);    // Default transitions
  static const Duration slow = Duration(milliseconds: 500);      // Page transitions
  
  // Curves
  static const Curve easeIn = Curves.easeIn;
  static const Curve easeOut = Curves.easeOut;
  static const Curve easeInOut = Curves.easeInOut;
  static const Curve bounceOut = Curves.bounceOut;
}
```

### 8.2 Common Animations

**Button Press**:
```dart
// Scale down slightly on tap
AnimatedScale(
  scale: _isPressed ? 0.95 : 1.0,
  duration: AppAnimations.fast,
  child: PrimaryButton(...),
)
```

**Like Animation**:
```dart
AnimatedScale(
  scale: _isLiked ? 1.2 : 1.0,
  duration: AppAnimations.fast,
  curve: AppAnimations.bounceOut,
  child: Icon(
    Icons.favorite,
    color: _isLiked ? AppColors.error : AppColors.gray600,
  ),
)
```

**Page Transition**:
```dart
PageRouteBuilder(
  pageBuilder: (context, animation, secondaryAnimation) => NextScreen(),
  transitionsBuilder: (context, animation, secondaryAnimation, child) {
    return FadeTransition(
      opacity: animation,
      child: SlideTransition(
        position: Tween<Offset>(
          begin: const Offset(1, 0), // Slide from right
          end: Offset.zero,
        ).animate(CurvedAnimation(
          parent: animation,
          curve: AppAnimations.easeInOut,
        )),
        child: child,
      ),
    );
  },
  transitionDuration: AppAnimations.normal,
)
```

---

## 9. Accessibility

### 9.1 WCAG 2.1 AA Compliance

**Color Contrast**:
- Text on background: minimum 4.5:1 ratio
- Large text (18pt+): minimum 3:1 ratio
- Icons/graphics: minimum 3:1 ratio

**Testing Tools**:
- WebAIM Contrast Checker: https://webaim.org/resources/contrastchecker/
- Figma plugins: Stark, Contrast

### 9.2 Semantic Labels

```dart
// ✅ GOOD: Semantic labels for screen readers
Semantics(
  label: 'catch.create_new'.tr(), // Translated to "Criar nova captura" in pt-BR
  button: true,
  child: FloatingActionButton(
    onPressed: () { /* ... */ },
    child: const Icon(Icons.add),
  ),
)

// ✅ GOOD: Image descriptions
Semantics(
  label: 'catch.photo_description'.tr(args: ['Tucunaré', '5']), // Translated to "Foto da captura: Tucunaré de 5kg" in pt-BR
  image: true,
  child: Image.network(photoUrl),
)

// ✅ GOOD: Exclude decorative elements
ExcludeSemantics(
  child: Icon(Icons.star, color: AppColors.gray300), // Decorative star
)
```

### 9.3 Touch Targets

**Minimum size**: 48x48 logical pixels (Material Design guideline)

```dart
// ✅ GOOD: Sufficient touch target
IconButton(
  iconSize: 24,
  padding: const EdgeInsets.all(12), // 24 + 12*2 = 48px total
  onPressed: () { /* ... */ },
  icon: const Icon(Icons.favorite),
)

// ❌ BAD: Too small
GestureDetector(
  onTap: () { /* ... */ },
  child: const Icon(Icons.favorite, size: 16), // Only 16px
)
```

---

## 10. Responsive Design

### 10.1 Breakpoints

```dart
class AppBreakpoints {
  static const double mobile = 600;    // 0-599: Mobile portrait
  static const double tablet = 1024;   // 600-1023: Tablet / Mobile landscape
  static const double desktop = 1440;  // 1024+: Desktop
}

// Usage
LayoutBuilder(
  builder: (context, constraints) {
    if (constraints.maxWidth < AppBreakpoints.mobile) {
      return MobileLayout();
    } else if (constraints.maxWidth < AppBreakpoints.tablet) {
      return TabletLayout();
    } else {
      return DesktopLayout();
    }
  },
)
```

### 10.2 Adaptive Spacing

```dart
// Adjust padding based on screen size
double getResponsivePadding(BuildContext context) {
  final width = MediaQuery.of(context).size.width;
  
  if (width < AppBreakpoints.mobile) {
    return AppSpacing.md; // 16px on mobile
  } else if (width < AppBreakpoints.tablet) {
    return AppSpacing.lg; // 24px on tablet
  } else {
    return AppSpacing.xl; // 32px on desktop
  }
}
```

---

## 11. Design Checklist

Before marking a feature as complete:

### Visual Design
- [ ] Colors match design system (primary, secondary, semantic)
- [ ] Typography uses correct styles (h1-h4, body, label, caption)
- [ ] Spacing follows 8pt grid (4, 8, 16, 24, 32, 48)
- [ ] Border radius consistent (sm=4, md=8, lg=12, xl=16)
- [ ] Shadows/elevation appropriate (1-4 levels)

### Components
- [ ] Buttons use PrimaryButton/SecondaryButton/TertiaryButton components
- [ ] Form inputs use AppTextField component
- [ ] Cards follow CatchCard/PesqueiroCard design patterns
- [ ] Badges use ValidationBadge component

### Accessibility
- [ ] Color contrast meets WCAG AA (4.5:1 text, 3:1 graphics)
- [ ] Touch targets minimum 48x48px
- [ ] Semantic labels for screen readers
- [ ] Keyboard navigation supported (web/desktop)

### Responsiveness
- [ ] Tested on iPhone SE (375x667) - smallest mobile
- [ ] Tested on iPhone 14 Pro Max (428x926) - largest mobile
- [ ] Tested on iPad (768x1024) - tablet
- [ ] Adjusts padding/layout for different screen sizes

### Animations
- [ ] Transitions use standard durations (fast=200ms, normal=300ms)
- [ ] Animations feel smooth (60fps target)
- [ ] Loading states implemented (spinners, skeletons)
- [ ] No janky animations on low-end devices

### Portuguese Language
- [ ] All user-facing strings in Portuguese (via i18n)
- [ ] Date/time formats localized (dd/mm/yyyy, 24h)
- [ ] Number formats localized (1.234,56 with comma decimal)
- [ ] Currency formatted as R$ 1.234,56

---

## 12. Changelog

| Date | Version | Changes |
|------|---------|---------|
| 2026-02-01 | 2.0 | Initial DESIGN_SYSTEM.md for Planning v2.0 |

---

**MANDATORY FOR ALL UI DEVELOPMENT**  
**Last Updated**: February 13, 2026  
**Questions?** Ask Design Lead or check [Figma](TBD)
