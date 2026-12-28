import 'package:flutter/material.dart';
import 'package:share_plus/share_plus.dart';
import 'package:url_launcher/url_launcher.dart';

import 'data/gallery_data.dart';
import 'screens/gallery_screen.dart';
import 'screens/gifts_screen.dart';
import 'screens/home_screen.dart';
import 'screens/treasures_screen.dart';
import 'screens/visit_screen.dart';
import 'state/app_state.dart';
import 'theme/app_theme.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final appState = await AppState.load();
  runApp(GoldenTreeApp(appState: appState));
}

class GoldenTreeApp extends StatelessWidget {
  const GoldenTreeApp({super.key, required this.appState});

  final AppState appState;

  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: GalleryInfo.name,
      debugShowCheckedModeBanner: false,
      theme: AppTheme.darkTheme,
      home: AppShell(appState: appState),
    );
  }
}

class AppShell extends StatefulWidget {
  const AppShell({super.key, required this.appState});

  final AppState appState;

  @override
  State<AppShell> createState() => _AppShellState();
}

class _AppShellState extends State<AppShell> {
  int _currentIndex = 0;

  Future<void> _launchUri(Uri uri, String fallbackMessage) async {
    try {
      final ok = await launchUrl(uri, mode: LaunchMode.externalApplication);
      if (!ok && mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(fallbackMessage)),
        );
      }
    } catch (_) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text(fallbackMessage)),
        );
      }
    }
  }

  void _callGallery() {
    _launchUri(
      Uri(scheme: 'tel', path: GalleryInfo.phoneDial),
      'Call ${GalleryInfo.phoneDisplay} to reach The Golden Tree.',
    );
  }

  void _openMaps() {
    _launchUri(
      Uri.parse(GalleryInfo.mapsUrl),
      'Address: ${GalleryInfo.address}',
    );
  }

  Future<void> _shareContact() async {
    try {
      await Share.share(
        '${GalleryInfo.name} — ${GalleryInfo.subtitle}\n'
        '${GalleryInfo.address}\n'
        'Phone: ${GalleryInfo.phoneDisplay}\n'
        'Hours: Mon–Sat 11:00 AM – 5:00 PM',
        subject: GalleryInfo.name,
      );
    } catch (_) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('${GalleryInfo.address} • ${GalleryInfo.phoneDisplay}'),
          ),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    final pages = [
      HomeScreen(
        onNavigateTab: (index) => setState(() => _currentIndex = index),
        onCallGallery: _callGallery,
      ),
      TreasuresScreen(
        appState: widget.appState,
        onCallGallery: _callGallery,
      ),
      GalleryScreen(onCallGallery: _callGallery),
      GiftsScreen(appState: widget.appState),
      VisitScreen(
        onCallGallery: _callGallery,
        onOpenMaps: _openMaps,
        onShareContact: _shareContact,
      ),
    ];

    return Scaffold(
      appBar: AppBar(
        toolbarHeight: 62,
        shape: const Border(
          bottom: BorderSide(color: AppColors.goldSoft),
        ),
        title: Row(
          children: [
            Container(
              width: 34,
              height: 34,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                border: Border.all(color: AppColors.gold),
              ),
              clipBehavior: Clip.antiAlias,
              child: Image.asset(
                GalleryInfo.sealAsset,
                fit: BoxFit.cover,
              ),
            ),
            const SizedBox(width: 10),
            const Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    'THE GOLDEN TREE',
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: TextStyle(
                      fontFamily: 'serif',
                      fontSize: 15,
                      fontWeight: FontWeight.w700,
                      letterSpacing: 1.0,
                      color: AppColors.gold,
                    ),
                  ),
                  Text(
                    GalleryInfo.subtitle,
                    maxLines: 1,
                    overflow: TextOverflow.ellipsis,
                    style: TextStyle(
                      fontSize: 11,
                      color: AppColors.mutedCream,
                    ),
                  ),
                ],
              ),
            ),
          ],
        ),
        actions: [
          Container(
            margin: const EdgeInsets.only(right: 12),
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
            decoration: BoxDecoration(
              color: const Color(0x22D4AF37),
              borderRadius: BorderRadius.circular(20),
              border: Border.all(color: AppColors.goldSoft),
            ),
            child: const Text(
              GalleryInfo.cityState,
              style: TextStyle(
                fontSize: 11,
                fontWeight: FontWeight.w600,
                color: AppColors.gold,
              ),
            ),
          ),
        ],
      ),
      body: IndexedStack(
        index: _currentIndex,
        children: pages,
      ),
      bottomNavigationBar: NavigationBar(
        selectedIndex: _currentIndex,
        onDestinationSelected: (index) => setState(() => _currentIndex = index),
        destinations: const [
          NavigationDestination(
            icon: Icon(Icons.home_outlined),
            selectedIcon: Icon(Icons.home),
            label: 'Home',
          ),
          NavigationDestination(
            icon: Icon(Icons.diamond_outlined),
            selectedIcon: Icon(Icons.diamond),
            label: 'Treasures',
          ),
          NavigationDestination(
            icon: Icon(Icons.photo_library_outlined),
            selectedIcon: Icon(Icons.photo_library),
            label: 'Gallery',
          ),
          NavigationDestination(
            icon: Icon(Icons.card_giftcard_outlined),
            selectedIcon: Icon(Icons.card_giftcard),
            label: 'Gifts',
          ),
          NavigationDestination(
            icon: Icon(Icons.location_on_outlined),
            selectedIcon: Icon(Icons.location_on),
            label: 'Visit',
          ),
        ],
      ),
    );
  }
}
