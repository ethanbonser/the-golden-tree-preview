import 'package:flutter/material.dart';

/// Deep forest-emerald and molten-gold heritage palette matching The Golden Tree brand poster.
abstract final class AppColors {
  static const Color background = Color(0xFF0A2416); // deep-forest-emerald
  static const Color surfaceLowest = Color(0xFF071A10);
  static const Color surfaceLow = Color(0xFF0C2A1A);
  static const Color surface = Color(0xFF0F2D1D); // rich-emerald
  static const Color surfaceElevated = Color(0xFF153B27);
  static const Color surfaceHighest = Color(0xFF1B4A31);

  static const Color gold = Color(0xFFD4AF37); // molten-gold
  static const Color goldHighlight = Color(0xFFFFF7CE);
  static const Color goldShadow = Color(0xFF9E6310);
  static const Color goldSoft = Color(0x59D4AF37); // ~35%
  static const Color goldHairline = Color(0x33D4AF37); // ~20%

  static const Color ivory = Color(0xFFFAF4E6); // crisp-ivory
  static const Color cream = Color(0xFFF3E2B3); // warm-champagne
  static const Color mutedCream = Color(0xB8F3E2B3);
  static const Color outline = Color(0xFF7F7663);
  static const Color outlineVariant = Color(0xFF4D4635);
  static const Color primaryContainer = Color(0xFF3C2F00);
  static const Color onPrimaryContainer = Color(0xFFFFEFCC);
  static const Color success = Color(0xFF7FD49A);

  static const LinearGradient goldGradient = LinearGradient(
    colors: [goldHighlight, gold, goldShadow],
    begin: Alignment.centerLeft,
    end: Alignment.centerRight,
  );

  static const LinearGradient goldVerticalGradient = LinearGradient(
    colors: [goldHighlight, gold, goldShadow],
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
  );

  static const LinearGradient cardGradient = LinearGradient(
    colors: [surfaceElevated, surface],
    begin: Alignment.topCenter,
    end: Alignment.bottomCenter,
  );
}

/// Application Material 3 theme.
abstract final class AppTheme {
  static ThemeData get darkTheme {
    final base = ThemeData.dark(useMaterial3: true);
    return base.copyWith(
      scaffoldBackgroundColor: AppColors.background,
      colorScheme: const ColorScheme.dark(
        primary: AppColors.gold,
        onPrimary: AppColors.background,
        primaryContainer: AppColors.primaryContainer,
        onPrimaryContainer: AppColors.onPrimaryContainer,
        secondary: Color(0xFFBEAA74),
        onSecondary: Color(0xFF241A00),
        surface: AppColors.surface,
        onSurface: AppColors.ivory,
        onSurfaceVariant: AppColors.cream,
        outline: AppColors.outline,
        outlineVariant: AppColors.outlineVariant,
      ),
      appBarTheme: const AppBarTheme(
        backgroundColor: AppColors.background,
        foregroundColor: AppColors.ivory,
        elevation: 0,
        scrolledUnderElevation: 0,
      ),
      cardTheme: CardThemeData(
        color: AppColors.surface,
        elevation: 0,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
          side: const BorderSide(color: AppColors.goldSoft),
        ),
      ),
      navigationBarTheme: NavigationBarThemeData(
        backgroundColor: AppColors.surface,
        indicatorColor: const Color(0x2ED4AF37),
        labelTextStyle: WidgetStateProperty.resolveWith((states) {
          final selected = states.contains(WidgetState.selected);
          return TextStyle(
            fontSize: 11,
            fontWeight: selected ? FontWeight.w700 : FontWeight.w500,
            color: selected ? AppColors.gold : AppColors.mutedCream,
          );
        }),
        iconTheme: WidgetStateProperty.resolveWith((states) {
          final selected = states.contains(WidgetState.selected);
          return IconThemeData(
            color: selected ? AppColors.gold : AppColors.mutedCream,
            size: 22,
          );
        }),
      ),
      inputDecorationTheme: InputDecorationTheme(
        filled: true,
        fillColor: AppColors.surface,
        hintStyle: const TextStyle(color: AppColors.mutedCream, fontSize: 14),
        contentPadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 13),
        border: OutlineInputBorder(
          borderRadius: BorderRadius.circular(28),
          borderSide: const BorderSide(color: AppColors.goldSoft),
        ),
        enabledBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(28),
          borderSide: const BorderSide(color: AppColors.goldSoft),
        ),
        focusedBorder: OutlineInputBorder(
          borderRadius: BorderRadius.circular(28),
          borderSide: const BorderSide(color: AppColors.gold, width: 1.4),
        ),
      ),
      snackBarTheme: const SnackBarThemeData(
        backgroundColor: AppColors.surfaceElevated,
        contentTextStyle: TextStyle(color: AppColors.ivory),
      ),
    );
  }
}
