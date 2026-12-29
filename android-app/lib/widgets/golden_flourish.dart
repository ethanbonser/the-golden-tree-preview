import 'package:flutter/material.dart';

import '../theme/app_theme.dart';

/// Molten-gold shader text helper.
class GoldGradientText extends StatelessWidget {
  const GoldGradientText(
    this.text, {
    super.key,
    required this.style,
    this.textAlign,
  });

  final String text;
  final TextStyle style;
  final TextAlign? textAlign;

  @override
  Widget build(BuildContext context) {
    return ShaderMask(
      blendMode: BlendMode.srcIn,
      shaderCallback: (bounds) =>
          AppColors.goldVerticalGradient.createShader(bounds),
      child: Text(
        text,
        textAlign: textAlign,
        style: style.copyWith(color: Colors.white),
      ),
    );
  }
}

/// Exact Stitch / Brand wordmark lockup:
/// Double-lined "THE", small-caps molten-gold "GOLDEN TREE",
/// ivory "ANTIQUES & RESALE GALLERY", and scrollwork flourish divider.
class GoldenTreeWordmark extends StatelessWidget {
  const GoldenTreeWordmark({
    super.key,
    this.titleSize = 26,
    this.capSize = 33,
  });

  final double titleSize;
  final double capSize;

  @override
  Widget build(BuildContext context) {
    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        // Double-lined THE
        Row(
          mainAxisSize: MainAxisSize.min,
          children: [
            _doubleLine(),
            const Padding(
              padding: EdgeInsets.symmetric(horizontal: 10),
              child: Text(
                'THE',
                style: TextStyle(
                  fontFamily: 'serif',
                  fontSize: 12,
                  fontWeight: FontWeight.w600,
                  letterSpacing: 3.2,
                  color: AppColors.ivory,
                ),
              ),
            ),
            _doubleLine(),
          ],
        ),
        const SizedBox(height: 3),
        // Molten-gold GOLDEN TREE with taller G and T
        ShaderMask(
          blendMode: BlendMode.srcIn,
          shaderCallback: (bounds) =>
              AppColors.goldVerticalGradient.createShader(bounds),
          child: Text.rich(
            TextSpan(
              style: TextStyle(
                fontFamily: 'serif',
                fontWeight: FontWeight.w700,
                fontSize: titleSize,
                letterSpacing: 1.8,
                height: 1.04,
                color: Colors.white,
              ),
              children: [
                TextSpan(text: 'G', style: TextStyle(fontSize: capSize)),
                const TextSpan(text: 'OLDEN '),
                TextSpan(text: 'T', style: TextStyle(fontSize: capSize)),
                const TextSpan(text: 'REE'),
              ],
            ),
            textAlign: TextAlign.center,
          ),
        ),
        const SizedBox(height: 4),
        const Text(
          'ANTIQUES & RESALE GALLERY',
          textAlign: TextAlign.center,
          style: TextStyle(
            fontSize: 10.5,
            fontWeight: FontWeight.w600,
            letterSpacing: 2.6,
            color: AppColors.ivory,
          ),
        ),
        const SizedBox(height: 10),
        const GoldFlourishDivider(width: 220),
      ],
    );
  }

  Widget _doubleLine() {
    return SizedBox(
      width: 54,
      child: Column(
        mainAxisSize: MainAxisSize.min,
        children: [
          Container(height: 1.2, color: const Color(0xB3D4AF37)),
          const SizedBox(height: 2.5),
          Container(height: 1, color: const Color(0x59D4AF37)),
        ],
      ),
    );
  }
}

/// Thin gold rule with centered scrollwork wave & dot.
class GoldFlourishDivider extends StatelessWidget {
  const GoldFlourishDivider({super.key, this.width = 180});

  final double width;

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: width,
      child: Row(
        children: [
          Expanded(
            child: Container(height: 1, color: const Color(0x73D4AF37)),
          ),
          Padding(
            padding: const EdgeInsets.symmetric(horizontal: 8),
            child: CustomPaint(
              size: const Size(28, 10),
              painter: _FlourishPainter(),
            ),
          ),
          Expanded(
            child: Container(height: 1, color: const Color(0x73D4AF37)),
          ),
        ],
      ),
    );
  }
}

class _FlourishPainter extends CustomPainter {
  @override
  void paint(Canvas canvas, Size size) {
    final paint = Paint()
      ..color = AppColors.gold
      ..style = PaintingStyle.stroke
      ..strokeWidth = 1.2
      ..strokeCap = StrokeCap.round;
    final path = Path()
      ..moveTo(1, size.height * 0.5)
      ..cubicTo(6, 1, 10, 1, 14, size.height * 0.5)
      ..cubicTo(18, size.height - 1, 22, size.height - 1, 27, size.height * 0.5);
    canvas.drawPath(path, paint);
    canvas.drawCircle(
      Offset(size.width * 0.5, size.height * 0.5),
      1.6,
      Paint()..color = AppColors.goldHighlight,
    );
  }

  @override
  bool shouldRepaint(covariant CustomPainter oldDelegate) => false;
}

/// Pill-shaped molten-gold gradient primary CTA button matching Stitch.
class GoldPillButton extends StatelessWidget {
  const GoldPillButton({
    super.key,
    required this.label,
    this.icon,
    required this.onTap,
  });

  final String label;
  final IconData? icon;
  final VoidCallback onTap;

  @override
  Widget build(BuildContext context) {
    return Material(
      color: Colors.transparent,
      child: InkWell(
        onTap: onTap,
        borderRadius: BorderRadius.circular(28),
        child: Ink(
          height: 48,
          decoration: BoxDecoration(
            gradient: AppColors.goldGradient,
            borderRadius: BorderRadius.circular(28),
          ),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.center,
            children: [
              if (icon != null) ...[
                Icon(icon, size: 19, color: AppColors.background),
                const SizedBox(width: 8),
              ],
              Text(
                label,
                style: const TextStyle(
                  fontSize: 14,
                  fontWeight: FontWeight.w700,
                  letterSpacing: 0.4,
                  color: AppColors.background,
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
