import { extendTheme } from '@chakra-ui/react';

const theme = extendTheme({
  fonts: {
    heading: `'Satoshi', 'DM Sans', sans-serif`,
    body: `'General Sans', 'DM Sans', sans-serif`,
  },
  colors: {
    brand: {
      50: '#fafafa',
      100: '#f5f5f5',
      200: '#e5e5e5',
      300: '#d4d4d4',
      400: '#a3a3a3',
      500: '#737373',
      600: '#525252',
      700: '#404040',
      800: '#262626',
      900: '#171717', // Primary Dark
    },
    accent: {
      50: '#fbf8f0',
      100: '#f5eeda',
      200: '#ebdbb4',
      300: '#dec385',
      400: '#d2a85e',
      500: '#D4AF37', // Gold CTA
      600: '#b48630',
      700: '#906429',
      800: '#755127',
      900: '#604323',
    }
  },
  components: {
    Button: {
      baseStyle: {
        fontWeight: '600',
        borderRadius: 'xl',
        transition: 'all 0.3s cubic-bezier(.08,.52,.52,1)',
      },
      variants: {
        solid: (props) => ({
          bg: props.colorScheme === 'brand' ? 'brand.900' : (props.colorScheme === 'accent' ? 'accent.500' : undefined),
          color: props.colorScheme === 'accent' ? 'white' : 'white',
          _hover: {
            bg: props.colorScheme === 'brand' ? 'brand.800' : (props.colorScheme === 'accent' ? 'accent.600' : undefined),
            transform: 'translateY(-2px)',
            boxShadow: '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -2px rgba(0, 0, 0, 0.05)',
          },
        }),
        outline: {
          borderRadius: 'xl',
          borderWidth: '2px',
          borderColor: 'brand.900',
          color: 'brand.900',
          _hover: {
            bg: 'brand.50',
            transform: 'translateY(-2px)',
          }
        },
        ghost: {
          _hover: {
            bg: 'brand.50',
          }
        }
      },
      defaultProps: {
        colorScheme: 'brand',
      }
    },
    Input: {
      variants: {
        outline: {
          field: {
            borderRadius: 'lg',
            borderWidth: '1px',
            borderColor: 'gray.200',
            bg: 'white',
            _hover: {
              borderColor: 'gray.300',
            },
            _focus: {
              boxShadow: '0 0 0 2px #D4AF37',
              borderColor: 'accent.500',
            }
          }
        }
      }
    },
    Card: {
      baseStyle: {
        container: {
          borderRadius: '2xl',
          boxShadow: 'sm',
          border: '1px solid',
          borderColor: 'gray.100',
          bg: 'white',
          transition: 'all 0.4s cubic-bezier(0.4, 0, 0.2, 1)',
          _hover: {
            boxShadow: 'xl',
            transform: 'translateY(-4px)',
            borderColor: 'gray.200',
          }
        }
      }
    }
  },
  styles: {
    global: {
      body: {
        bg: '#FAFAFA',
        color: 'brand.900',
        lineHeight: '1.6',
      },
      // Premium Global Layout Classes (Liquid Glass & Modern Minimal)
      '.glass': {
        bg: 'rgba(255, 255, 255, 0.65)',
        backdropFilter: 'blur(20px)',
        WebkitBackdropFilter: 'blur(20px)',
        borderBottom: '1px solid rgba(255, 255, 255, 0.8)',
      },
      '.glass-card': {
        bg: 'rgba(255, 255, 255, 0.7)',
        backdropFilter: 'blur(24px)',
        WebkitBackdropFilter: 'blur(24px)',
        border: '1px solid rgba(255, 255, 255, 0.9)',
        boxShadow: '0 10px 25px -5px rgba(0, 0, 0, 0.04), 0 8px 10px -6px rgba(0, 0, 0, 0.01)',
      },
      '.glass-dark': {
        bg: 'rgba(23, 23, 23, 0.75)',
        backdropFilter: 'blur(24px)',
        WebkitBackdropFilter: 'blur(24px)',
        border: '1px solid rgba(255, 255, 255, 0.1)',
        color: 'white',
      },
      '::selection': {
        background: 'accent.200',
        color: 'brand.900',
      }
    }
  }
});

export default theme;
